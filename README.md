# LUMINA-AI

![LUMINA-AI: Smart Offline AI Learning Hub](assets/banner.jpeg)

**Smart offline AI learning hub: edge computing powered by solar energy for digital education in remote areas.**

PKM-KC 2026 (Program Kreativitas Mahasiswa - Karsa Cipta) - Universitas Trunojoyo

Model on Hugging Face: https://huggingface.co/WebDesigner019/lumina-ai-qwen2.5-1.5b

> **Status: v0.1 pilot.** The pipeline (curriculum data -> fine-tuning -> 4-bit GGUF -> offline inference on a
> Raspberry Pi 4) works end to end. The training set is a 40-example pilot, so answer quality is **not**
> production-ready. See [Known limitations](#known-limitations).

## What is LUMINA-AI?

Many students cannot rely on stable internet or electricity. LUMINA-AI is a self-contained device: a
Raspberry Pi 4 runs a small fine-tuned language model locally, creates its own Wi-Fi network, and is powered by a
50 Wp solar panel with battery storage. Students connect a phone to the local Wi-Fi and chat with an AI tutor for
Mathematics and Science (Kurikulum Merdeka, SMP/MTs) with no internet connection.

## Model at a glance

| | |
|---|---|
| Base model | Qwen2.5-1.5B-Instruct (`unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit`) |
| Method | QLoRA via Unsloth: r=16, alpha=16, 1.18% trainable parameters (18,464,768 of 1,562,179,072) |
| Data | 40 instruction-response pairs (JSONL), Kurikulum Merdeka Fase D, Kelas VII |
| Training | 3 epochs, learning rate 2e-4, effective batch size 8, context 2048, Tesla T4 (Colab Pro) |
| Export | merged 16-bit -> GGUF -> Q4_K_M (about 986 MB) |
| Target hardware | Raspberry Pi 4 Model B, 4 GB RAM |

## Repository layout

```
lumina-ai/
|-- README.md
|-- .gitignore
|-- data/
|   |-- master_training.jsonl       # 40-pair pilot dataset
|   `-- README.md                   # fields, scope, provenance
|-- config/
|   |-- system_prompt_training.txt  # prompt used in the training rows
|   `-- system_prompt_full_draft.txt
|-- training/
|   |-- LUMINA_AI_Training_v0.1.ipynb   # exported Colab run, with outputs
|   `-- train_lumina.py                 # same pipeline as a script
`-- docs/
    |-- training_run_v0.1.md        # hyperparameters, environment, results
    |-- curriculum_source_register.md
    |-- source_coverage.xlsx
    `-- run_on_raspberry_pi.md
```

## Curriculum coverage vs. training coverage

- **Target coverage:** Kelas VII-IX (Fase D). Six official textbooks (Matematika and IPA, Kelas VII, VIII, IX) are
  verified in the [source register](docs/curriculum_source_register.md).
- **Training coverage so far:** Kelas VII only, two books, four topics:

| Topic | Pairs |
|---|---:|
| Aljabar Dasar | 10 |
| Bilangan dan Pecahan | 10 |
| Gerak dan Gaya | 10 |
| Zat dan Perubahannya | 10 |

The Kelas VIII and IX books are verified and staged for the expansion phase; they have not been used in training.

## Reproduce the training

1. Open Google Colab, select a T4 GPU, and upload `data/master_training.jsonl`.
2. Add a Colab secret named `HF_TOKEN` if you want to push to Hugging Face. Never paste tokens into notebooks or code.
3. Run `training/train_lumina.py` cell by cell (or the notebook in the same folder).

To run the exported model on a Raspberry Pi, see [`docs/run_on_raspberry_pi.md`](docs/run_on_raspberry_pi.md).

## Known limitations

- Only 40 training pairs, so coverage and reliability are limited.
- No systematic baseline-vs-fine-tuned evaluation has been completed yet.
- Spot checks of the pilot model showed weak factual quality on some answers, and generated practice problems
  can be mathematically incoherent (for example, answer options that do not contain the correct answer).
- The dataset was written with AI assistance and has not yet been reviewed by teachers.

## Roadmap

- [ ] Expand the dataset to several hundred pairs per topic and retrain
- [ ] Baseline vs fine-tuned evaluation with a correctness rubric
- [ ] Teacher validation of data and answers
- [ ] Extend training to Kelas VIII and IX
- [ ] Longer energy-endurance and multi-user tests on the Raspberry Pi

## Team

Muhammad Mansur Adam (team lead), Ahmad Gilang Akhsan Al Fani, Muhammad Al-Rhosit, Siti Hasanah.
Supervisor: Muhammad Imron Romadhon, M.Pd. Universitas Trunojoyo.

## Acknowledgements

Built on [Qwen2.5](https://huggingface.co/Qwen) (check the base model card for its license),
[Unsloth](https://github.com/unslothai/unsloth), and [llama.cpp](https://github.com/ggml-org/llama.cpp).
Curriculum content is based on official Kurikulum Merdeka textbooks published by the Indonesian
Ministry of Education; the textbooks themselves are not redistributed here.

## License and copyright

- The code and documentation in this repository are released under the [MIT License](LICENSE).
- The LUMINA-AI computer program is registered as a Hak Cipta (copyright) work.
- The fine-tuned model follows the license of its base model, Qwen2.5-1.5B-Instruct. Check the base model card on Hugging Face.
- The Kurikulum Merdeka textbooks belong to the Indonesian Ministry of Education and are not redistributed here.
