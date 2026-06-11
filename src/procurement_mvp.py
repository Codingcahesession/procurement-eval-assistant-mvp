import argparse
import json
from pathlib import Path


def load_json(path: str):
    return json.loads(Path(path).read_text(encoding="utf-8"))


def generate_tender_summary(brief: dict) -> str:
    scope = "\n".join(f"- {item}" for item in brief["scope"])
    return f"""# Tender Draft Summary

## Project
{brief['project_title']}

## Background
{brief['background']}

## Scope
{scope}

## Timeline
{brief['timeline_days']} calendar days

## Evaluation
Technical: {brief['technical_weight']}%\nFinancial: {brief['financial_weight']}%

> Public MVP note: This is a simplified template, not a legal tender document.
"""


def evaluate_bids(brief: dict, bids: list[dict]) -> list[dict]:
    mandatory = brief["mandatory_requirements"]
    qualified = []
    for bid in bids:
        missing = [m for m in mandatory if not bid.get(m, False)]
        if missing:
            qualified.append({"vendor": bid["vendor"], "status": "Disqualified", "reason": f"Missing: {', '.join(missing)}"})
        else:
            qualified.append({"vendor": bid["vendor"], "status": "Qualified", "price": bid["price"], "technical_score": bid["technical_score"]})

    valid_prices = [b["price"] for b in qualified if b["status"] == "Qualified"]
    lowest_price = min(valid_prices) if valid_prices else None

    results = []
    for bid in qualified:
        if bid["status"] != "Qualified":
            results.append(bid)
            continue
        financial_score = (lowest_price / bid["price"]) * 100
        total = (bid["technical_score"] * brief["technical_weight"] / 100) + (financial_score * brief["financial_weight"] / 100)
        results.append({**bid, "financial_score": round(financial_score, 2), "total_score": round(total, 2)})

    return sorted(results, key=lambda r: r.get("total_score", -1), reverse=True)


def main() -> None:
    parser = argparse.ArgumentParser()
    parser.add_argument("--brief", default="data/sample_tender_brief.json")
    parser.add_argument("--bids", default="data/sample_bids.json")
    args = parser.parse_args()

    brief = load_json(args.brief)
    bids = load_json(args.bids)

    Path("outputs").mkdir(exist_ok=True)
    Path("outputs/tender_summary.md").write_text(generate_tender_summary(brief), encoding="utf-8")
    Path("outputs/evaluation_results.json").write_text(json.dumps(evaluate_bids(brief, bids), indent=2), encoding="utf-8")

    print("Saved outputs to outputs/")


if __name__ == "__main__":
    main()
