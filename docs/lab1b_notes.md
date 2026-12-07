# Lab 1b notes

One line per change you made to the prompt or settings, and the score after it.

| Run | What I changed | Passed (out of 12) |
|1| Baseline (`temperature=0.0`, initial `INSTRUCTION` and 3 few-shot examples on `groq/openai/gpt-oss-20b`) | 5/8 (hit Groq 8k TPM rate limit on message 9) |
| 2 | Clarified `egyptian` vs. `arabic` definitions with Egyptian dialect cues | 6/7|
| 3 | Checked remaining messages (`M37`–`M55`) for Franco, spaced order IDs, and mixed style | 8/12  |
| 4| 
- `intent` and `order_id` normalization (`DK 10533` -> `DK-10533`) matched across the remaining messages (`M37`–`M55`).
- Main remaining errors are `language` classification on Latin-script Egyptian (`M43` -> `egyptian` instead of `franco`) and English+Franco messages (`M55` -> `franco` instead of `mixed`) |10/12|