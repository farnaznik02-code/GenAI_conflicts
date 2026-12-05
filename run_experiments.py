import json
import os
from pathlib import Path
from groq import Groq

client = Groq(api_key=os.environ["GROQ_API_KEY"])
MODELS = ["openai/gpt-oss-20b", "qwen/qwen3.8-27b"]

PAIRS = {
    "pair1_batchnorm": {
        "paper_a": (
            "Title: Batch Normalization: Accelerating Deep Network Training by Reducing Internal Covariate Shift "
            "(Ioffe & Szegedy, 2015). Abstract summary: Normalizing layer inputs reduces internal covariate shift, "
            "allowing higher learning rates and faster training of deep neural networks."
        ),
        "paper_b": (
            "Title: How Does Batch Normalization Help Optimization? (Santurkar et al., 2018). Abstract summary: "
            "Internal covariate shift is not the primary cause of BatchNorm's effectiveness; rather, BatchNorm "
            "smooths the optimization landscape and improves gradient behavior."
        ),
    },
    "pair2_scaling_laws": {
        "paper_a": (
            "Title: Scaling Laws for Neural Language Models (Kaplan et al., 2020). Abstract summary: "
            "Under compute scaling, model parameter count N should grow much faster than dataset size D."
        ),
        "paper_b": (
            "Title: Training Compute-Optimal Large Language Models (Hoffmann et al., 2022). Abstract summary: "
            "Under a fixed compute budget, model size and training tokens should scale in equal proportions."
        ),
    },
    "pair3_emergent_abilities": {
        "paper_a": (
            "Title: Emergent Abilities of Large Language Models (Wei et al., 2022). Abstract summary: "
            "Emergent abilities appear in larger models and cannot be predicted simply by extrapolating "
            "performance from smaller models."
        ),
        "paper_b": (
            "Title: Are Emergent Abilities of Large Language Models a Mirage? (Schaeffer et al., 2023). "
            "Abstract summary: Apparent emergence is an artifact of nonlinear or discontinuous evaluation "
            "metrics rather than true abrupt capability shifts at scale."
        ),
    },
}

ALLOWED_TYPES = (
    "contradictory_results, methodological_disagreement, replication_failure, "
    "definition_or_scope_mismatch, effect_size_disagreement, outdated_information"
)

ZERO_SHOT_PROMPT = f"""Compare Paper A and Paper B on the same research question and identify their scientific conflict.

Return ONLY a valid JSON object with these exact keys:
- "conflicting_claim": concise string stating the main claim where Paper A and Paper B disagree
- "conflict_type": one of [{ALLOWED_TYPES}]
- "explanation": 2 to 4 sentences explaining the disagreement clearly

Paper A:
{{paper_a}}

Paper B:
{{paper_b}}
"""

FEW_SHOT_STRUCTURED_PROMPT = f"""You are analyzing scientific papers for conflicting claims.
First compare Paper A's core claim and mechanism/method with Paper B's core claim and mechanism/method, then identify where they disagree.

Example input:
Paper A: A study claims method X boosts accuracy on benchmark Y using standard tuning.
Paper B: A follow-up study evaluates method X with stronger baselines and finds no accuracy gain.
Example JSON output:
{{{{
  "conflicting_claim": "Method X improves accuracy on benchmark Y compared to strong baselines.",
  "conflict_type": "replication_failure",
  "explanation": "Paper A reports accuracy gains for method X on benchmark Y. Paper B re-evaluates the approach using stronger baselines and observes no meaningful improvement. This points to a replication issue under more rigorous baseline comparisons."
}}}}

Now analyze this pair and return ONLY a valid JSON object with these exact keys:
- "conflicting_claim": concise string stating the main claim where Paper A and Paper B disagree
- "conflict_type": one of [{ALLOWED_TYPES}]
- "explanation": 2 to 4 sentences explaining the disagreement clearly

Paper A:
{{paper_a}}

Paper B:
{{paper_b}}
"""


def fix_text(value):
    if isinstance(value, str):
        return (
            value.replace("’", "'")
            .replace("‑", "-")
            .replace("–", "-")
            .replace("—", "-")
        )
    if isinstance(value, dict):
        return {k: fix_text(v) for k, v in value.items()}
    if isinstance(value, list):
        return [fix_text(item) for item in value]
    return value


def call_json(prompt: str) -> dict:
    last_err = None
    for model in MODELS:
        try:
            resp = client.chat.completions.create(
                model=model,
                messages=[{"role": "user", "content": prompt}],
                temperature=0,
                response_format={"type": "json_object"},
                reasoning_effort="low" if model.startswith("openai/") else "none",
                max_completion_tokens=1500,
            )
            raw = resp.choices[0].message.content or "{}"
            return fix_text(json.loads(raw))
        except Exception as exc:
            last_err = exc
    raise RuntimeError(f"All models failed: {last_err}")


def main() -> None:
    out_dir = Path("outputs")
    out_dir.mkdir(exist_ok=True)

    strategies = {
        "zero_shot": ZERO_SHOT_PROMPT,
        "few_shot_structured": FEW_SHOT_STRUCTURED_PROMPT,
    }

    for pair_id, texts in PAIRS.items():
        for strat_name, template in strategies.items():
            rendered_prompt = template.replace("{paper_a}", texts["paper_a"]).replace("{paper_b}", texts["paper_b"])
            data = call_json(rendered_prompt)
            payload = {
                "pair_id": pair_id,
                "strategy": strat_name,
                **data,
            }
            out_path = out_dir / f"{pair_id}_{strat_name}.json"
            out_path.write_text(
                json.dumps(payload, indent=2, ensure_ascii=False),
                encoding="utf-8",
            )
            print(f"Saved: {out_path}")


if __name__ == "__main__":
    main()