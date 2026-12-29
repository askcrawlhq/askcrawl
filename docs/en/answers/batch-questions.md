# How do I ask hundreds of questions across ChatGPT and Perplexity in one command?

Save the questions as a CSV file and run `askcrawl batch`. AskCrawl asks every question on the ChatGPT and Perplexity websites, or any other platform you name, and writes the answers, sources, searches and cost to a folder. If it stops halfway, the same command continues without charging twice. It needs `askcrawl` 0.5.0 or later, from PyPI or npm.

## Run it

```csv
client,prompt
Acme,best crm for small business
Acme,best free crm
Globex,best project management tool
```

Save that as `questions.csv`. Only `prompt` is required. `client` splits the results and the cost when you work for several clients.

```bash
pip install askcrawl
export ASKCRAWL_API_KEY="your key"   # https://www.askcrawl.com/console/keys/?ref=gh-askcrawl&utm_source=github-docs&utm_content=en-batch-questions
askcrawl batch questions.csv --engines chatgpt.web,perplexity.web --samples 3
```

This quotes the whole batch for free and submits nothing:

```text
18 answers (3 questions × 2 platform(s), 2 clients) in 2 job(s), at most $0.045 in all.
Quote only. Nothing was submitted or charged. To run it, add --max-spend 0.045
```

Add the limit to start. If the batch could cost more, no job is submitted:

```bash
askcrawl batch questions.csv --engines chatgpt.web,perplexity.web --samples 3 --max-spend 0.045
```

Each job takes at most 100 prompts and 500 answers. The command splits larger tables for you. Failed answers are free and are tried once more.

## What you get

| File | What it holds |
|---|---|
| `answers.csv` | One row per answer, with the client, prompt, platform and full text |
| `sources.csv` | One row per source: `used` in the answer, `listed` only, or `unknown` when the platform does not say |
| `searches.csv` | What the AI searched for, on platforms that show it |
| `missing.csv` | Failed answers, refusals and questions without an AI answer, and whether each was charged |
| `costs.csv` | The cost per client and in total |

## Ask the same questions next week

```bash
askcrawl again FOLDER
```

This asks the same batch again at the usual price and compares the two runs: which questions changed who they recommend, which pages were used, and which changes have too few answers to tell.

## In Python

```python
from askcrawl import AskCrawl

client = AskCrawl()
plan = client.batch("questions.csv", ["chatgpt.web", "perplexity.web"], 3)  # quote only
print(plan.planned, "answers, at most $" + plan.max_charge)
if input("Type yes to submit: ") == "yes":
    done = client.batch("questions.csv", ["chatgpt.web", "perplexity.web"], 3, max_spend=plan.max_charge)
    print(done.folder, done.charged_by_client, len(done.missing))
```

Changing the questions, their order, the client names, the platforms or the samples makes a new batch, paid in full. [Full documentation](https://www.askcrawl.com/docs/batch/?ref=gh-askcrawl&utm_source=github-docs&utm_content=en-batch-questions) · [All platforms and prices](../platforms/README.md) · [All questions](README.md)
