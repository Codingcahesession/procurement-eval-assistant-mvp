# Procurement Evaluation Assistant MVP

Public MVP version of an AI-assisted tender drafting and bid evaluation workflow.

> This repository is a public MVP reconstruction of a larger private procurement AI system. Client-specific rules, production code, and confidential tender templates are not included.

## What this MVP demonstrates

- structured tender brief input
- generation of public-safe tender sections
- bid compliance checks
- weighted technical/financial scoring
- human-review-first workflow

## Quick start

```bash
python src/procurement_mvp.py --brief data/sample_tender_brief.json --bids data/sample_bids.json
```

## Why this matters

Procurement workflows often require consistent documents, auditable evaluation, and clear disqualification logic. This MVP shows how a structured AI-support system can assist without replacing human approval.
