import json
from pathlib import Path

GOLD_DIR = Path("gold")
OUT_DIR = Path("outputs")

PAIR_MAP = {
    "pair1_batchnorm": "Nikjoo-pair1.json",
    "pair2_scaling_laws": "Nikjoo-pair2.json",
    "pair3_emergent_abilities": "Nikjoo-pair3.json",
}

STRATEGIES = ["zero_shot", "few_shot_structured"]


def load_json(path: Path) -> dict:
    return json.loads(path.read_text(encoding="utf-8"))


def main() -> None:
    print("=" * 80)
    print("GOLD VS MODEL OUTPUTS COMPARISON")
    print("=" * 80)

    for pair_prefix, gold_filename in PAIR_MAP.items():
        gold_path = GOLD_DIR / gold_filename
        if not gold_path.exists():
            print(f"\n[!] Gold file not found: {gold_path}")
            continue

        gold = load_json(gold_path)
        gold_type = gold.get("conflict_type", "N/A")
        gold_claim = gold.get("conflicting_claim", "N/A")

        print(f"\n### {gold_filename} ({pair_prefix})")
        print(f"  GOLD conflict_type    : {gold_type}")
        print(f"  GOLD conflicting_claim: {gold_claim}")

        for strat in STRATEGIES:
            out_path = OUT_DIR / f"{pair_prefix}_{strat}.json"
            if not out_path.exists():
                print(f"  [-] Missing output: {out_path}")
                continue

            out = load_json(out_path)
            out_type = out.get("conflict_type", "N/A")
            out_claim = out.get("conflicting_claim", "N/A")
            out_expl = out.get("explanation", "N/A")
            match = "MATCH" if out_type == gold_type else "DIFF"

            print(f"\n  [{strat}] -> conflict_type: {out_type} ({match})")
            print(f"    conflicting_claim: {out_claim}")
            print(f"    explanation      : {out_expl}")

    print("\n" + "=" * 80)


if __name__ == "__main__":
    main()