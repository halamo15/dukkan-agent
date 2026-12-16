Team: hala  ·  Question set: `eval/rag_questions.jsonl` 
Model (`DUKKAN_MODEL`): `groq/openai/gpt-oss-20b`  ·  Judge (`JUDGE_MODEL`): `groq/openai/gpt-oss-20b`  ·  Embedding model: `intfloat/multilingual-e5-small`

## Scores

Paste the row that `python eval/evaluate_rag.py --label <name>` prints. Record every run, even when a score gets worse.

| Run | Questions | Hit rate @5 | MRR | Correctness | Faithfulness | Citation accuracy | What changed |
| --- | ---: | ---: | ---: | ---: | ---: | ---: | --- |
| baseline | 10 | 85.7% | 1.00 | 85.7% | 85.7% | 85.7% | nothing (Lab 2a solution; 3 errors on R06/R07/R10) |
| (label التغيير الثاني، مثلاً strict-prompt) | 10 | (من مخرجات التشغيل الجديد) | (من مخرجات التشغيل الجديد) | (من مخرجات التشغيل الجديد) | (من مخرجات التشغيل الجديد) | (من مخرجات التشغيل الجديد) | (وصف التغيير الواحد اللي عملتيه) |

## The three worst cases (step 3)

| Question ID | Failed at (retrieval / answer) | Why, in one line | Fix to try (slide 28) |
| --- | --- | --- | --- |
| R05 | retrieval | Franco query retrieved Arabic chunks and missed `returns.en.md §2.3` and `§3`. | Fix language handling / retrieval filter or chunking so matching policy sections are retrieved. |
| R04 | answer | Answer added an unsupported claim about filing a ticket not present in the retrieved chunk. | Stricter prompt requiring answers to stay strictly grounded in retrieved chunks. |
| R06 | error (API/JSON) | Groq returned `BadRequestError` (`Failed to validate JSON`) during evaluation. | Retry / adjust judge prompt or rate-limit delay (`--delay`) and re-check. |

## The one change we made (step 4)

- Change: (مثلاً: Stricter prompt in answer generation to prevent unsupported claims and enforce exact policy citations)
- Why we expected it to help: (مثلاً: Prevents the agent from adding extra steps like filing a ticket outside the retrieved policy chunk, improving faithfulness.)
- Why the scores moved (one sentence, even if they got worse): (اكتبي هنا جملة واحدة بعد تشغيل التقييم الثاني توضح سبب تغيّر الأرقام أو ثباتها.)

## Spot check (judge vs us)

Read two answers yourself. Did you agree with the judge's verdict? If not, which one and why:
- Checked `R01` and `R04`: Agreed with the judge on `R01` (accurate card refund window of 7–10 business days and valid citation) and agreed on `R04` (correctly rejected worn shoes, but added an unsupported ticket step outside `returns.en.md §2.2`).

## Through the coordinator (step 6)

Lab 2a question 1 ("Can I return shoes I wore once?") through `dukkan_coordinator`: routed to `returns_agent` , cited `[returns.en.md §2.2]` 