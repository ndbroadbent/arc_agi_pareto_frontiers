#!/usr/bin/env python3
"""
Historical ARC-AGI Results Database

Compiled from:
- https://arxiv.org/html/2412.04604v2 (ARC Prize 2024 Technical Report)
- https://arcprize.org/blog/oai-o3-pub-breakthrough
- https://arcprize.org/blog/2024-progress-arc-agi-pub
- https://lab42.global/past-challenges/2022-arcathon/
- https://lab42.global/past-challenges/2023-arcathon/
- https://jeremyberman.substack.com/
- https://www.kaggle.com/c/abstraction-and-reasoning-challenge
- Various blog posts and announcements

Key dates:
- Nov 2019: ARC benchmark published by François Chollet
- Jun 2020: First Kaggle competition ends (icecuber wins with 20%)
- Jul 2022: ARCathon 2022 starts (Lab42)
- Jan 2023: ARCathon 2022 ends (Michael Hodel 1st with 6%, later 30%+)
- Dec 2023: ARCathon 2023 ends (30% tied record)
- Jun-Nov 2024: ARC Prize 2024
- Dec 2024: o3 announcement
"""

from dataclasses import dataclass
from datetime import date
from typing import Optional


@dataclass
class ARCResult:
    """A single ARC-AGI benchmark result"""
    name: str                    # Model/method name
    score: float                 # Score as percentage (0-100)
    cost_per_task: float         # Cost in USD per task
    date: date                   # Date of result
    dataset: str                 # v1_Private_Eval, v1_Semi_Private, v1_Public_Eval, etc.
    model_used: Optional[str]    # Underlying model (GPT-4o, Claude, etc.)
    source: str                  # Source URL or reference
    notes: Optional[str] = None


# Historical results database - manually compiled from sources
HISTORICAL_RESULTS = [
    # =========================================================================
    # 2020 - First Kaggle Competition (Jun 2020)
    # =========================================================================
    ARCResult(
        name="Icecuber (Kaggle 2020)",
        score=20.0,
        cost_per_task=0.10,  # Estimated compute cost for DSL search
        date=date(2020, 6, 11),
        dataset="v1_Private_Eval",
        model_used="Brute-force DSL",
        source="ARC Prize 2024 Technical Report",
        notes="First Kaggle winner, 142 hand-crafted unary functions"
    ),
    ARCResult(
        name="2020 Ensemble (all teams)",
        score=49.0,
        cost_per_task=1.00,  # Estimated
        date=date(2020, 6, 11),
        dataset="v1_Private_Eval",
        model_used="Ensemble of all submissions",
        source="ARC Prize 2024 Technical Report",
        notes="49% of private eval solved by at least one team"
    ),

    # =========================================================================
    # 2021 - Record broken
    # =========================================================================
    ARCResult(
        name="2021 Record",
        score=28.5,
        cost_per_task=0.20,  # Estimated
        date=date(2021, 12, 1),
        dataset="v1_Private_Eval",
        model_used="Ensemble methods",
        source="Lab42 SOTA article",
        notes="Record broken via ensembling existing approaches"
    ),

    # =========================================================================
    # 2022 - ARCathon 2022 (Jul 2022 - Jan 2023)
    # =========================================================================
    ARCResult(
        name="Michael Hodel (ARCathon 2022)",
        score=6.0,
        cost_per_task=0.15,
        date=date(2023, 1, 13),
        dataset="v1_Private_Eval",
        model_used="Program synthesis",
        source="Lab42 ARCathon 2022",
        notes="1st place during competition; later raised record to 30%+"
    ),
    ARCResult(
        name="Michael Hodel (post-ARCathon)",
        score=30.5,
        cost_per_task=0.20,
        date=date(2023, 2, 1),
        dataset="v1_Private_Eval",
        model_used="Program synthesis + ensembling",
        source="Lab42 SOTA article",
        notes="New world record after ARCathon 2022"
    ),

    # =========================================================================
    # 2023 - ARCathon 2023
    # =========================================================================
    ARCResult(
        name="Team SM (ARCathon 2023)",
        score=30.0,
        cost_per_task=0.20,
        date=date(2023, 12, 31),
        dataset="v1_Private_Eval",
        model_used="Custom",
        source="Lab42 ARCathon 2023",
        notes="Shared 1st place, tied world record"
    ),
    ARCResult(
        name="MindsAI (ARCathon 2023)",
        score=30.0,
        cost_per_task=0.20,
        date=date(2023, 12, 31),
        dataset="v1_Private_Eval",
        model_used="Custom",
        source="Lab42 ARCathon 2023",
        notes="Shared 1st place (Jack Cole), tied world record"
    ),
    ARCResult(
        name="Team armo (ARCathon 2023)",
        score=29.0,
        cost_per_task=0.20,
        date=date(2023, 12, 31),
        dataset="v1_Private_Eval",
        model_used="Custom",
        source="Lab42 ARCathon 2023",
        notes="3rd place (Motoki Saitama)"
    ),
    ARCResult(
        name="MindsAI 2023 (end of year)",
        score=33.0,
        cost_per_task=0.30,
        date=date(2023, 12, 31),
        dataset="v1_Private_Eval",
        model_used="Custom",
        source="ARC Prize 2024 Technical Report",
        notes="End of 2023 state of the art"
    ),

    # =========================================================================
    # Mid-2024 - Base model performance (pass@1)
    # =========================================================================
    ARCResult(
        name="GPT-4o (direct)",
        score=5.0,
        cost_per_task=0.05,
        date=date(2024, 5, 13),
        dataset="v1_Semi_Private",
        model_used="GPT-4o",
        source="ARC Prize 2024 Technical Report",
        notes="Direct prompting, pass@1"
    ),
    ARCResult(
        name="GPT-4o (direct)",
        score=9.0,
        cost_per_task=0.05,
        date=date(2024, 5, 13),
        dataset="v1_Public_Eval",
        model_used="GPT-4o",
        source="ARC Prize 2024 Technical Report",
    ),
    ARCResult(
        name="Gemini 1.5 (direct)",
        score=4.5,
        cost_per_task=0.04,
        date=date(2024, 5, 14),
        dataset="v1_Semi_Private",
        model_used="Gemini 1.5",
        source="ARC Prize 2024 Technical Report",
        notes="Direct prompting, pass@1"
    ),
    ARCResult(
        name="Gemini 1.5 (direct)",
        score=8.0,
        cost_per_task=0.04,
        date=date(2024, 5, 14),
        dataset="v1_Public_Eval",
        model_used="Gemini 1.5",
        source="ARC Prize 2024 Technical Report",
    ),
    ARCResult(
        name="Claude 3.5 Sonnet (direct)",
        score=14.0,
        cost_per_task=0.06,
        date=date(2024, 6, 20),
        dataset="v1_Semi_Private",
        model_used="Claude 3.5 Sonnet",
        source="ARC Prize 2024 Technical Report",
        notes="Direct prompting, pass@1"
    ),
    ARCResult(
        name="Claude 3.5 Sonnet (direct)",
        score=21.0,
        cost_per_task=0.06,
        date=date(2024, 6, 20),
        dataset="v1_Public_Eval",
        model_used="Claude 3.5 Sonnet",
        source="ARC Prize 2024 Technical Report",
    ),

    # =========================================================================
    # Mid-2024 - Ryan Greenblatt
    # =========================================================================
    ARCResult(
        name="Ryan Greenblatt",
        score=42.0,
        cost_per_task=400.0,  # Estimated: ~2048 programs/task with GPT-4o
        date=date(2024, 6, 1),
        dataset="v1_Public_Eval",
        model_used="GPT-4o",
        source="ARC Prize 2024 Technical Report",
        notes="LLM-guided program synthesis, ~2048 programs/task"
    ),
    ARCResult(
        name="Ryan Greenblatt",
        score=43.0,
        cost_per_task=400.0,
        date=date(2024, 6, 1),
        dataset="v1_Semi_Private",
        model_used="GPT-4o",
        source="ARC Prize 2024 Technical Report",
        notes="LLM-guided program synthesis"
    ),

    # =========================================================================
    # Sept 2024 - o1-preview
    # =========================================================================
    ARCResult(
        name="o1-preview",
        score=18.0,
        cost_per_task=0.50,
        date=date(2024, 9, 12),
        dataset="v1_Semi_Private",
        model_used="o1-preview",
        source="ARC Prize 2024 Technical Report",
        notes="Direct prompting, pass@1"
    ),
    ARCResult(
        name="o1-preview",
        score=21.0,
        cost_per_task=0.50,
        date=date(2024, 9, 12),
        dataset="v1_Public_Eval",
        model_used="o1-preview",
        source="ARC Prize 2024 Technical Report",
    ),

    # =========================================================================
    # Nov 2024 - ARC Prize 2024 Kaggle winners
    # =========================================================================
    ARCResult(
        name="ARChitects (Kaggle 1st)",
        score=53.5,
        cost_per_task=0.20,  # Constrained Kaggle compute
        date=date(2024, 11, 10),
        dataset="v1_Private_Eval",
        model_used="TTT approach",
        source="ARC Prize 2024 Technical Report",
        notes="Kaggle winner, open source, test-time training"
    ),
    ARCResult(
        name="ARChitects",
        score=56.0,  # From evaluations.json
        cost_per_task=0.20,
        date=date(2024, 11, 10),
        dataset="v1_Semi_Private",
        model_used="TTT approach",
        source="evaluations.json",
        notes="Semi-private verification score"
    ),
    ARCResult(
        name="Guillermo Barbadillo (Kaggle 2nd)",
        score=40.0,
        cost_per_task=0.20,
        date=date(2024, 11, 10),
        dataset="v1_Private_Eval",
        model_used="Program synthesis",
        source="ARC Prize 2024 Technical Report",
        notes="Kaggle 2nd place"
    ),
    ARCResult(
        name="alijs (Kaggle 3rd)",
        score=40.0,
        cost_per_task=0.20,
        date=date(2024, 11, 10),
        dataset="v1_Private_Eval",
        model_used="Brute-force ensembling",
        source="ARC Prize 2024 Technical Report",
        notes="Kaggle 3rd place, Agnis Liukis"
    ),
    ARCResult(
        name="MindsAI 2024",
        score=55.5,
        cost_per_task=0.30,  # Estimated
        date=date(2024, 11, 10),
        dataset="v1_Private_Eval",
        model_used="TTT + custom",
        source="ARC Prize 2024 Technical Report",
        notes="Highest score, not open sourced"
    ),

    # =========================================================================
    # Dec 2024 - ARC-AGI-Pub leaderboard entries
    # =========================================================================
    ARCResult(
        name="Jeremy Berman (Dec 2024)",
        score=53.6,
        cost_per_task=29.0,  # Estimated: 500 functions/task
        date=date(2024, 12, 6),
        dataset="v1_Semi_Private",
        model_used="Claude 3.5 Sonnet",
        source="ARC Prize 2024 Progress Blog",
        notes="Evolutionary test-time compute, 500 functions/task"
    ),
    ARCResult(
        name="Jeremy Berman (Dec 2024)",
        score=58.5,
        cost_per_task=29.0,
        date=date(2024, 12, 6),
        dataset="v1_Public_Eval",
        model_used="Claude 3.5 Sonnet",
        source="ARC Prize 2024 Progress Blog",
    ),
    ARCResult(
        name="Akyürek et al. (MIT TTT)",
        score=47.5,
        cost_per_task=5.0,  # Estimated: custom 8B model
        date=date(2024, 12, 1),
        dataset="v1_Semi_Private",
        model_used="8B custom fine-tuned",
        source="ARC Prize 2024 Technical Report",
        notes="Test-time training on 400k synthetic tasks"
    ),
    ARCResult(
        name="Akyürek et al. (MIT TTT)",
        score=62.8,
        cost_per_task=5.0,
        date=date(2024, 12, 1),
        dataset="v1_Public_Eval",
        model_used="8B custom fine-tuned",
        source="ARC Prize 2024 Technical Report",
    ),

    # =========================================================================
    # Dec 2024 - o3 preview
    # Note: o3 costs have been revised multiple times. Using evaluations.json.
    # Original blog showed ~$26/task; later revised to $200 based on o3-pro pricing.
    # =========================================================================
    ARCResult(
        name="o3-preview (low compute)",
        score=75.7,
        cost_per_task=200.0,  # From evaluations.json
        date=date(2024, 12, 20),
        dataset="v1_Semi_Private",
        model_used="o3-preview",
        source="evaluations.json",
        notes="6 samples; cost revised from ~$26 to $200"
    ),
    ARCResult(
        name="o3-preview (high compute)",
        score=87.5,
        cost_per_task=4560.0,
        date=date(2024, 12, 20),
        dataset="v1_Semi_Private",
        model_used="o3-preview",
        source="evaluations.json",
        notes="1024 samples, 5.7B tokens"
    ),
    ARCResult(
        name="o3-preview (low compute)",
        score=82.8,
        cost_per_task=167.0,
        date=date(2024, 12, 20),
        dataset="v1_Public_Eval",
        model_used="o3-preview",
        source="evaluations.json",
    ),
    ARCResult(
        name="o3-preview (high compute)",
        score=91.5,
        cost_per_task=1900.0,
        date=date(2024, 12, 20),
        dataset="v1_Public_Eval",
        model_used="o3-preview",
        source="evaluations.json",
    ),

    # =========================================================================
    # 2025 - Historical entries (not from evaluations.json)
    # Most 2025 data comes from evaluations.json and is loaded dynamically
    # =========================================================================
    ARCResult(
        name="Jeremy Berman (Sept 2025)",
        score=79.6,
        cost_per_task=8.42,
        date=date(2025, 9, 1),
        dataset="v1_Semi_Private",
        model_used="Unknown",
        source="jeremyberman.substack.com",
        notes="Natural-language programs, 24x more efficient than o3"
    ),
    ARCResult(
        name="Jeremy Berman (Sept 2025)",
        score=29.4,
        cost_per_task=30.40,
        date=date(2025, 9, 1),
        dataset="v2_Semi_Private",
        model_used="Unknown",
        source="jeremyberman.substack.com",
        notes="New SOTA on ARC-AGI-2"
    ),
    ARCResult(
        name="Product-of-Experts (Franzen et al.)",
        score=71.6,
        cost_per_task=0.02,  # ~$1/GPU-hour
        date=date(2025, 5, 1),
        dataset="v1_Public_Eval",  # NOT semi-private
        model_used="NeMo-Minitron-8B (fine-tuned)",
        source="https://arxiv.org/abs/2505.07859",
        notes="ICML 2025, fully public code at github.com/da-fr/Product-of-Experts-ARC-Paper"
    ),
    ARCResult(
        name="NVARC (Kaggle 2025 winner)",
        score=27.64,
        cost_per_task=0.20,
        date=date(2025, 11, 1),
        dataset="v2_Semi_Private",
        model_used="4B fine-tuned",
        source="NVIDIA Blog",
        notes="ARC Prize 2025 Kaggle winner, Ivan Sorokin & Jean-Francois Puget"
    ),
]


def get_results_by_dataset(dataset: str = "v1_Semi_Private") -> list[ARCResult]:
    """Get all results for a specific dataset"""
    return [r for r in HISTORICAL_RESULTS if r.dataset == dataset]


def print_historical_timeline():
    """Print chronological timeline of results"""
    results = sorted(HISTORICAL_RESULTS, key=lambda r: (r.date, r.dataset))

    print("=" * 110)
    print("HISTORICAL ARC-AGI RESULTS TIMELINE")
    print("=" * 110)
    print(f"\n{'Date':<12} {'Name':<35} {'Score':>7} {'Cost/Task':>12} {'Dataset':<20}")
    print("-" * 110)

    for r in results:
        print(f"{r.date.isoformat():<12} {r.name[:34]:<35} {r.score:>6.1f}% ${r.cost_per_task:>10.2f} {r.dataset:<20}")


def print_cost_evolution():
    """Print how costs have evolved for similar score levels"""
    print("\n" + "=" * 80)
    print("COST EVOLUTION BY SCORE BRACKET")
    print("=" * 80)

    brackets = [
        (20, 30, "20-30%"),
        (30, 40, "30-40%"),
        (40, 50, "40-50%"),
        (50, 60, "50-60%"),
        (70, 80, "70-80%"),
        (80, 100, "80%+"),
    ]

    for low, high, label in brackets:
        # Combine Private and Semi-Private for historical view
        matches = [r for r in HISTORICAL_RESULTS
                   if low <= r.score < high and r.dataset in ("v1_Private_Eval", "v1_Semi_Private")]
        if matches:
            matches.sort(key=lambda r: r.date)
            print(f"\n{label} accuracy:")
            for r in matches:
                print(f"  {r.date.isoformat()}: {r.name[:30]:<30} ${r.cost_per_task:>8.2f}/task  ({r.dataset})")


if __name__ == "__main__":
    print_historical_timeline()
    print_cost_evolution()
