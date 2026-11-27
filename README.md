---
pretty_name: Delve Into Corpus Study
configs:
- config_name: default
  data_files:
  - split: counts
    path: counts.csv
---

# Who says “delve into”? A corpus comparison of historical news and early ChatGPT

Research note · 27 November 2026 · Version 1.0

## Abstract

We counted *delve* and *delve into* in three pre-ChatGPT national news samples and in two identified early ChatGPT releases. WildChat's GPT-4 snapshot used the exact phrase at 35.66 per million English assistant words versus 4.87 for GPT-3.5 Turbo, a 7.33-fold observed difference. In 2010–2021 news, common-year standardized frequencies ordered the three samples as United States > Britain > Nigeria. Neither contrast identifies who rated or trained a model. A prompt-matched general-Q&A corpus shows that lexical overrepresentation is not uniform across tasks.

## 1. Historical news

We used the publisher's free random [News on the Web sample](https://www.corpusdata.org/formats.asp), not the full commercial corpus. We selected Great Britain (GB), Nigeria (NG) and the United States (US), with the same years (2010–2021 inclusive) and genre (web news). A sample country describes a source, not an author's nationality or dialect. We joined each text ID to independent published metadata and excluded 234 records with conflicting country or year labels. We removed markup, records under 30 words, leading comment headings and exact normalized-text duplicates, and discarded exact duplicates spanning countries. Some comments, quoted material or syndicated content may remain. Both Nigerian and British samples exceed two million eligible words.

| Source country | Articles | Words | Exact delve: hits (per M) | Exact delve into hits | Exact delve into per M [95% interval] | Year-standardized exact phrase per M |
|---|---:|---:|---:|---:|---:|---:|
| Nigeria | 13,975 | 6,734,652 | 7 (1.04) | 5 | 0.74 [0.24, 1.73] | 0.74 |
| Britain | 26,298 | 16,093,569 | 46 (2.86) | 24 | 1.49 [0.95, 2.22] | 1.62 |
| United States | 64,882 | 41,174,363 | 103 (2.50) | 82 | 1.99 [1.58, 2.47] | 1.69 |

Common-year rates use the same weight in each country: the smallest eligible word count across the three countries in each year. Leaving out one host at a time gave exact phrase rates of Nigeria 0.60–0.80, Britain 1.37–1.54, United States 1.92–2.01 per million. Host refers to the URL hostname with a leading www removed, not an independently verified newspaper identity. The annual estimates are retained in the aggregate data.

The corpus provider [changed its country-assignment method from 2020](https://www.corpusdata.org/limitations_now.asp), including later AI-assisted guesses about some previously unseen domains. The articles are historical; some national metadata were assigned retrospectively. Restricting to 2010–2019 gave Nigeria 0.95 per million (5 hits), Britain 1.80 per million (20 hits), United States 1.81 per million (29 hits). For the full window the exact phrase occurred in 5 distinct Nigeria articles, 24 distinct Britain articles, 81 distinct United States articles. The provider also removes some words from source texts and documents residual duplication and boilerplate.

## 2. Early ChatGPT

We used shard 0 of the original WildChat-1M train split ([Allen Institute for AI](https://huggingface.co/datasets/allenai/WildChat-1M)), a bounded first-shard sample, not a representative sample of all ChatGPT use. Retained English-labelled conversations and English-labelled assistant turns only, dated 2023-04-09 through 2023-05-04. User, system and other turns contributed no word counts.

| Model | Conversations | Assistant turns | Assistant words | Exact delve: hits (per M) | Exact delve into hits | Exact delve into per M [95% interval] |
|---|---:|---:|---:|---:|---:|---:|
| gpt-3.5-turbo-0301 | 16,163 | 49,306 | 8,427,226 | 83 (9.85) | 41 | 4.87 [3.49, 6.60] |
| gpt-4-0314 | 12,362 | 24,404 | 7,991,607 | 430 (53.81) | 285 | 35.66 [31.64, 40.05] |

The phrase represented 49.4% of exact *delve* hits for GPT-3.5 versus 66.3% for GPT-4. Thus the 7.33-fold phrase-rate difference reflects both more use of the word and a higher share followed by *into*.

Excluding any conversation in which a user's text contained the target or an inflection gave 4.41 per million for GPT-3.5 and 34.04 for GPT-4. This checks obvious lexical echo, not topic, prompt mix or self-selection of models. Chat tiers may differ in advice and creative-writing requests. Do not compare the historical and model rates as if they were the same genre.

## 3. Cross-checks

- **Same questions:** [HC3](https://huggingface.co/datasets/Hello-SimpleAI/HC3), taking the first human and model answers only when both were nonblank: 23,865 matched questions. Exact *delve into*: early ChatGPT 0 in 4,280,860 words (0.00/million), humans 3 in 3,172,742 words (0.95/million). Exact *delve*: early ChatGPT 1 in 4,280,860 words (0.23/million), humans 7 in 3,172,742 words (2.21/million). This is not a matched GPT-4 evaluation and does not use the same prompts as WildChat.
- **Other historical source:** [ICE Nigeria](https://datastore.uni-muenster.de/records/96rnk-n3395) written, without speaker tags: exact *delve into* 2 in 397,715 words (5.03/million). The free pre-ChatGPT GloWbE sample is thin in Nigeria (43,000 words); all three samples were zero for the exact phrase, so it does not constrain the country comparison well.
- **Biomedical register:** From [Juzek and Ward's released PubMed samples](https://github.com/tjuzek/delve), 2020 vs 2024 exact phrase: 0 in 1,095,683 words (0.00/million) vs 7 in 1,236,434 words (5.66/million). These are published abstracts, not known ChatGPT responses. The authors retain the full GPT-generated abstract set outside this release; their [COLING paper](https://aclanthology.org/2025.coling-main.426/) is a separate direct model experiment.

## 4. Counting and interpretation

Counts use case-insensitive word boundaries. The exact phrase requires whitespace between *delve* and *into*. The separate inflection analyses include *delve*, *delves*, *delved* and *delving*. Denominators count Unicode letter sequences, with internal apostrophes allowed. Exact Poisson count intervals describe rare-token counting uncertainty under independence, not all article, author, site or conversation clustering; the leave-one-host ranges and the prompt-exclusion check are separate sensitivity analyses. Confidence intervals do not cover selection bias.

The tests separate three questions: historical frequency, model frequency in a measured setting, and attribution to training data or raters. Even a historical national difference could make a linguistic pathway plausible, not show that annotators caused the model's usage. Conversely, no difference in news would not exclude influence in another register. The data contain neither rater provenance nor base-versus-post-training checkpoint tests for these OpenAI models. We did not measure later spoken adoption.

## Reproduction and data

See [SOURCES.md](SOURCES.md), [the input manifest](manifest.json) and the [aggregate dataset](counts.csv). Only aggregated counts are redistributed. No original chat turns, news text, abstracts, speaker data or identifying fields are included.
