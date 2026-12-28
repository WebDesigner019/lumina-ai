# Dataset - `master_training.jsonl` (v0.1 pilot)

40 instruction-response pairs, JSON Lines, UTF-8, shuffled (seed 42) so subjects interleave.

| Topic | Subject | Pairs |
|---|---|---:|
| Aljabar Dasar | Matematika | 10 |
| Bilangan dan Pecahan | Matematika | 10 |
| Gerak dan Gaya | IPA | 10 |
| Zat dan Perubahannya | IPA | 10 |

## Fields

| Field | Meaning |
|---|---|
| `system` | Tutor persona prompt (identical in every row) |
| `instruction` | Simulated student question, casual Indonesian |
| `output` | Step-by-step, Socratic-style tutor answer |
| `metadata` | `subject`, `topic`, `subtopic`, `source_file`, `printed_pages` |

## Scope

Kurikulum Merdeka, Fase D (SMP/MTs), **Kelas VII only**, within the page ranges approved in
[`docs/curriculum_source_register.md`](../docs/curriculum_source_register.md):

- Matematika Kelas VII - Bilangan dan Pecahan (printed pp. 1-82), Aljabar Dasar (pp. 123-158)
- IPA Kelas VII - Zat dan Perubahannya (pp. 45-80), Gerak dan Gaya (pp. 111-134)

`printed_pages` in the metadata is the approved range for the topic, not a citation of the exact page a pair came from.

## Provenance

The pairs were written in a conversational tutor style, with AI assistance, and aligned to the concepts
within the approved page ranges. They were **not copied from the textbooks**, and the textbook PDFs are
not distributed in this repository. The set has **not yet been reviewed by teachers**.
