# System prompts

- `system_prompt_training.txt` - the exact (condensed) system prompt stored in the `system` field of
  every row in `data/master_training.jsonl`. This is what the v0.1 model was fine-tuned with.
- `system_prompt_full_draft.txt` - the fuller four-rule draft (academic accuracy, Socratic method,
  inclusive and friendly language, contextual explanations). Intended for the deployed chat
  interface. It was **not** the text used in the v0.1 training rows, so keep the two in sync before the
  next training run.
