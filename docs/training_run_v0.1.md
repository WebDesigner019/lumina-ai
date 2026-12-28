# LUMINA-AI v0.1 — Fine-Tuning Run Documentation (Proof-of-Concept)

**⚠️ Read this first:** everything below documents your **40-row sanity-check
run** — the one that proved your Colab → Unsloth → GGUF → Hugging Face
pipeline works end-to-end. It is **not** your production training run. Keep
this document, but plan to re-issue it with updated numbers once Siti's
full-scale dataset is trained.

---

## 1. Source Textbooks Used in This Training Run

Only 2 of your 6 register-verified textbooks were actually drawn on for this
dataset:

| Title | Class | Publisher & Year | ISBN |
|---|---|---|---|
| Matematika SMP/MTs Kelas VII | VII | Kemendikbudristek, 2022 | 978-602-244-883-9 |
| Ilmu Pengetahuan Alam SMP/MTs Kelas VII (Edisi Revisi) | VII | Kemendikbudristek, 2023 | 978-623-118-457-3 |

**The other 4 verified sources are not yet used** — reserved for later
expansion per your register:

| Title | Class | Publisher & Year | ISBN |
|---|---|---|---|
| Ilmu Pengetahuan Alam SMP/MTs Kelas VIII (Edisi Revisi) | VIII | Kemendikbudristek, 2024 | 978-623-388-560-7 |
| Matematika SMP/MTs Kelas VIII | VIII | Kemendikbudristek, 2022 | 978-602-427-919-6 |
| Ilmu Pengetahuan Alam SMP/MTs Kelas IX (Edisi Revisi) | IX | Kemendikdasmen, 2025 | 978-634-00-2430-2 |
| Matematika SMP/MTs Kelas IX | IX | Kemendikbudristek, 2022 | 978-602-427-918-9 |

## 2. Books, Pages, and Documents

- **2 textbooks** used as curriculum scope for this run
- **Approved page ranges drawn on:** Math pp. 1-82 & 123-158 (~118 pages); IPA pp. 45-80 & 111-134 (~60 pages) — **~178 pages of curriculum scope** underlying the 40 examples
- **Important honesty note:** the 40 instruction-output pairs were written fresh to match the concepts and difficulty level within these approved page ranges — they were **not extracted verbatim, line-by-line, from the PDFs**. This is intentional (verbatim extraction would create copyright and "textbook-paragraph tone" problems for a conversational tutor), but your report should describe the dataset as "curriculum-aligned, authored" rather than "extracted," to stay accurate.

## 3. Training Samples

- **40 instruction-output pairs total**
- 20 Matematika / 20 IPA
- 10 pairs per topic across the four approved topics: Bilangan dan Pecahan, Aljabar Dasar, Zat dan Perubahannya, Gerak dan Gaya

## 4. Dataset Format

- **JSON Lines (`.jsonl`)**, UTF-8, one JSON object per line
- Fields per entry: `system`, `instruction`, `output`, and a `metadata` object (`subject`, `topic`, `subtopic`, `source_file`, `printed_pages`)
- File: `master_training.jsonl`, 45,883 bytes, 40 lines (confirmed from your Colab upload log)

## 5. Training Method

- **QLoRA-style fine-tuning**: base model loaded in 4-bit precision, with LoRA adapters trained on top (via Unsloth's `FastLanguageModel`)
- LoRA rank (r) = 16, alpha = 16, dropout = 0
- Target modules: `q_proj, k_proj, v_proj, o_proj, gate_proj, up_proj, down_proj` (all major linear layers)
- Trainable parameters: **18,464,768 of 1,562,179,072 total (1.18%)** — confirmed from training log

## 6. Hyperparameters

| Parameter | Value |
|---|---|
| Epochs | 3 |
| Learning rate | 2e-4 |
| Per-device batch size | 2 |
| Gradient accumulation steps | 4 |
| Effective batch size | 8 (2 × 4 × 1 GPU) |
| Optimizer | adamw_8bit |
| LR scheduler | linear, 5 warmup steps |
| Context length (max_seq_length) | 2,048 tokens |
| Seed | 3407 |

## 7. Compute Environment & Duration

- **GPU:** NVIDIA Tesla T4, 14.5 GB usable VRAM, via Google Colab Pro
- **Actual training compute time: 27 seconds** (15 optimizer steps, confirmed from log: `[15/15 00:27, Epoch 3/3]`) — this short duration is a direct result of the small 40-row dataset, not a shortcut
- **Total pipeline wall-clock time: ~25-30 minutes**, covering environment setup, model download, training, GGUF merge/conversion, and upload to Hugging Face (based on session timestamps 19:36–20:03)

## 8. Base Model

- `unsloth/Qwen2.5-1.5B-Instruct-bnb-4bit` — a 4-bit pre-quantized build of Alibaba's Qwen2.5-1.5B-Instruct, chosen for its strong native Indonesian-language support and compatibility with the Raspberry Pi 4's 4GB memory budget

## 9. Fine-Tuned Model

- Repository: **`WebDesigner019/lumina-ai-qwen2.5-1.5b`** on Hugging Face (confirmed uploaded and public at `huggingface.co/WebDesigner019/lumina-ai-qwen2.5-1.5b`)
- Suggested display name for your report: **LUMINA-AI v0.1 (Qwen2.5-1.5B fine-tune, proof-of-concept)**

## 10. GGUF Conversion & Quantization

1. LoRA adapters merged into the base model at 16-bit precision
2. Merged model converted from Hugging Face format to GGUF F16 via `llama.cpp`'s conversion script
3. F16 GGUF quantized down to **Q4_K_M** (4-bit, medium quality-size tradeoff — the standard recommendation for resource-constrained edge devices)
4. Output file: `Qwen2.5-1.5B-Instruct.Q4_K_M.gguf`, **986 MB**, confirmed uploaded successfully
5. An Ollama Modelfile was also auto-generated as a bonus artifact, if you ever want to test locally via Ollama instead of raw `llama.cpp`

## 11. Evaluation Results — ⚠️ Gap to close before your report

**Be careful here — there is currently no valid before/after comparison to report.** Only one post-training inference test was run (asking about the difference between physical and chemical changes), and the answer it gave was not factually coherent — it described chemical change from rubbing coal as producing "gas, liquid, or other solid," which isn't correct physics and doesn't reflect what was in the training data.

This is expected at this scale (40 examples, 3 epochs) and is not a failure of your pipeline — but it means **you cannot yet write "the fine-tuned model outperforms the base model"** in your report, because that comparison hasn't actually been run. Before your progress report is due, you need:
1. A **baseline test**: ask the un-tuned base model the same set of questions
2. The **same questions** asked of the fine-tuned model
3. A simple scoring rubric (even a 3-point scale: correct / partially correct / incorrect), ideally checked by Siti or a teacher against the textbook content
4. This becomes valid only once run on the full-scale dataset — testing the current 40-row model isn't worth reporting as your final evaluation

## 12. Notebook Evidence & Output Files

- **Notebook:** `training/LUMINA_AI_Training_v0.1.ipynb` in this repository (exported from Google Colab, outputs preserved)
- **Training log evidence:** step-by-step loss table (Step 1: 2.109 → Step 14: 1.163), confirming the loss decreased consistently across all 15 steps
- **Output files confirmed on disk/HF:**
  - `lumina-ai-gguf/` — merged 16-bit intermediate model
  - `lumina-ai-gguf_gguf/Qwen2.5-1.5B-Instruct.Q4_K_M.gguf` — final quantized model (this is the file for the Raspberry Pi)
  - Ollama Modelfile
  - Full model pushed to `huggingface.co/WebDesigner019/lumina-ai-qwen2.5-1.5b`

---

## Next steps

1. Expand the dataset to several hundred pairs per topic from the same approved page ranges, then retrain.
2. Run a baseline-vs-fine-tuned evaluation on a fixed question set with a simple correctness rubric.
3. Have teachers review the dataset and the evaluation answers.
4. Extend training coverage from Kelas VII to the verified Kelas VIII and IX books.
