---
name: research-paper-writing
description: Build source-backed research paper comparisons, audit benchmark claims against papers and implementations, and draft related work or motivation with explicit limitations. Use for evidence matrices, research gaps, and scholarly synthesis.
---

# Research paper writing

Match the requested language, venue, document structure and level of detail. If the user wants discussion, give an outline or table in chat. When editing a project, identify the authoritative source, check version control, and preserve handwritten material.

## Start with a question

Write the specific inference the reader wants to make. For example, does a high interaction pass rate establish accurate rendering? Identify two plausible outcomes that would give the same reported score. Use that ambiguity to choose the comparison columns.

## Collect evidence

1. Inventory the supplied papers, versions, official repositories and data. Distinguish tasks, methods, judges and validation studies. Group work by the question it answers.
2. Follow one actual sample from model input to scored output. Record what the model sees, what only the evaluator sees, what runs, and what is aggregated.
3. Read [the audit checklist](references/audit.md) for protocols and failure cases. For each consequential claim keep a locator such as a PDF page and table or a commit and line range. Separate author reports, code observations, reproduced measurements, interpretations and proposals.
4. When sources disagree, state the discrepancy and version. Never infer absence from an unsuccessful search. Keep unverified claims visible as unknown. Do not present a planned method as an experimental result.

## Build the comparison

Use one row per comparable method or setting. Prefer short descriptions of the measured quantity over checkmarks. Separate scope from scoring when the table becomes wide. For a reproducible table copy [the example CSV](references/example.csv), use one record per cell and run:

```sh
python3 scripts/matrix.py evidence.csv > matrix.md
```

The script preserves first-seen order, rejects duplicate cells and displays missing evidence. Verify each rendered cell against its source. For LaTeX, escape special characters and check page breaks, widths and links after compilation.

## Draft and test the argument

Lead with a specific observation. Explain what prior work establishes, identify a remaining uncertainty and propose a test that resolves it. Cite the closest competing method before claiming novelty. Avoid universal claims unless the review establishes them. Give denominators, conditions and uncertainty when reporting numerical findings. End with an observable difference the proposed experiment could falsify.

Before delivery check that the prose and table agree, all numbers are traceable, references resolve, and no private research has been copied to public examples. Report unresolved issues. Keep release and publication decisions within the user's authorization.
