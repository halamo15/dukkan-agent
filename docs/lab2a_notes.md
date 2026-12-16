# Lab 2a notes — policy answers from Qdrant

Team: _hala___  ·  Model (`DUKKAN_MODEL`): ___groq/openai/gpt-oss-20b_  ·  Embedding model: ____

## Ingestion (step 2)

| Item | Value |
| --- | --- |
| Chunks stored | |
| English / Arabic chunks | |
| Time taken | |

## The six questions (step 6)

Paste the agent's reply and mark it. "Cited" means the source in square brackets matches a section that `search_policies` returned (check the trace).

| # | Question | Reply (short) | Correct? | Cited correctly? | Right language? |
| --- | --- | --- | --- | --- | --- |
| 1 | You can’t return shoes that have been worn, even once, unless they’re defective. [returns.en.md §2.2] |yes |yes |yes |
| 2 | هل الشحن مجاني للإسكندرية؟ |You can’t return shoes that have been worn, even once, unless they’re defective. [returns.en.md §2.2] | yes|yes | yes|
| 3 | الضمان على الموبايل كام شهر؟ |ضمان الموبايل 12 شهرًا من تاريخ الاستلام. [warranty.ar.md §2.1] |yes | yes| yes|
| 4 | 3ayez arga3 7aga kant sale | Sure, to return an item you bought, just contact Dukkan support with your order ID and explain why you want to return it. They’ll create a return request and arrange a courier pickup. [returns.en.md §5]| yes|yes | yes|
| 5 | How long does a refund take to reach my card? |After the return is received and verified, card refunds take 7 to 10 business days to appear on your statement. [returns.en.md §6.2] |yes |yes |yes |
| 6 | Do you sell iPhones in Saudi Arabia? | | n/a | no citation expected | |

## One thing that surprised us

_One or two sentences: a wrong chunk, a score, a language problem._
