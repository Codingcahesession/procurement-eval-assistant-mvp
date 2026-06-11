# Architecture Notes

The private version combined structured inputs, deterministic validation, and LLM-assisted drafting. This MVP uses pure Python rules and templates to keep the public version safe and reproducible.

Workflow:

1. User provides tender brief.
2. System generates tender sections from a safe template.
3. Bid records are checked against mandatory criteria.
4. Qualified bids receive weighted scores.
5. Output is saved for human review.
