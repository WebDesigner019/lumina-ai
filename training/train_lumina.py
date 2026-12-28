"""
LUMINA-AI v0.1 - QLoRA fine-tuning pipeline (Unsloth + Qwen2.5-1.5B-Instruct).

Built for Google Colab (Tesla T4). The authoritative record of the original run is the exported
notebook in this folder; this script is the same pipeline in re-runnable form. It was syntax-checked
but has not been re-executed end to end in this exact form, so treat the notebook as the reference.

Colab setup (same installs as the original run):
    !pip install unsloth
    !pip install --no-deps "xformers<0.0.27" trl peft accelerate bitsandbytes

Hugging Face token: in Colab, add a secret named HF_TOKEN (key icon in the left sidebar).
Elsewhere, set the HF_TOKEN environment variable. Never paste a token into this file.
"""
import os

from unsloth import FastLanguageModel  # import Unsloth before trl/transformers/peft
import torch
from datasets import load_dataset
from transformers import TrainingArguments
from trl import SFTTrainer

BASE_MODEL = "unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit"
DATA_FILE = "data/master_training.jsonl"
HF_REPO = "WebDesigner019/lumina-ai-qwen2.5-1.5b"
MAX_SEQ_LENGTH = 2048
PUSH_TO_HUB = False  # set True to upload the GGUF to Hugging Face


def get_hf_token():
    try:
        from google.colab import userdata
        return userdata.get("HF_TOKEN")
    except Exception:
        return os.environ.get("HF_TOKEN")


def load_model():
    model, tokenizer = FastLanguageModel.from_pretrained(
        model_name=BASE_MODEL,
        max_seq_length=MAX_SEQ_LENGTH,
        dtype=None,  # auto-detect (float16 on T4)
        load_in_4bit=True,
    )
    model = FastLanguageModel.get_peft_model(
        model,
        r=16,
        target_modules=["q_proj", "k_proj", "v_proj", "o_proj",
                        "gate_proj", "up_proj", "down_proj"],
        lora_alpha=16,
        lora_dropout=0,
        bias="none",
        use_gradient_checkpointing="unsloth",
        random_state=3407,
    )
    return model, tokenizer


def load_data(tokenizer):
    dataset = load_dataset("json", data_files=DATA_FILE, split="train")

    def to_chat_text(example):
        text = tokenizer.apply_chat_template(
            [
                {"role": "system", "content": example["system"]},
                {"role": "user", "content": example["instruction"]},
                {"role": "assistant", "content": example["output"]},
            ],
            tokenize=False,
            add_generation_prompt=False,
        )
        return {"text": text}

    return dataset.map(to_chat_text)


def train(model, tokenizer, dataset):
    trainer = SFTTrainer(
        model=model,
        tokenizer=tokenizer,
        train_dataset=dataset,
        dataset_text_field="text",
        max_seq_length=MAX_SEQ_LENGTH,
        packing=False,
        args=TrainingArguments(
            per_device_train_batch_size=2,
            gradient_accumulation_steps=4,   # effective batch size 8
            warmup_steps=5,
            num_train_epochs=3,
            learning_rate=2e-4,
            fp16=not torch.cuda.is_bf16_supported(),
            bf16=torch.cuda.is_bf16_supported(),
            logging_steps=1,
            optim="adamw_8bit",
            weight_decay=0.01,
            lr_scheduler_type="linear",
            seed=3407,
            output_dir="outputs",
            # The original run hit a PicklingError while saving a checkpoint right after the
            # last step (two copies of trl's SFTConfig loaded in one session). Skipping
            # intermediate checkpoints avoids it; only the final export matters here.
            save_strategy="no",
            report_to="none",
        ),
    )
    return trainer.train()


def quick_test(model, tokenizer, system_prompt):
    """Read a few generations by eye before exporting."""
    FastLanguageModel.for_inference(model)
    messages = [
        {"role": "system", "content": system_prompt},
        {"role": "user", "content": "Kak, apa bedanya perubahan fisika dan perubahan kimia?"},
    ]
    inputs = tokenizer.apply_chat_template(
        messages, add_generation_prompt=True, return_tensors="pt", return_dict=True
    ).to("cuda")
    out = model.generate(**inputs, max_new_tokens=300, temperature=0.3, do_sample=True)
    print(tokenizer.decode(out[0], skip_special_tokens=True))


def export_gguf(model, tokenizer):
    model.save_pretrained_gguf("lumina-ai-gguf", tokenizer, quantization_method="q4_k_m")
    if PUSH_TO_HUB:
        model.push_to_hub_gguf(HF_REPO, tokenizer,
                               quantization_method="q4_k_m", token=get_hf_token())


if __name__ == "__main__":
    model, tokenizer = load_model()
    dataset = load_data(tokenizer)
    print(dataset[0]["text"][:500])
    train(model, tokenizer, dataset)
    quick_test(model, tokenizer, dataset[0]["system"])
    export_gguf(model, tokenizer)
