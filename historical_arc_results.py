#!/usr/bin/env python3
"""
Historical ARC-AGI Results Database

Compiled from:
- https://arxiv.org/html/2412.04604v2 (ARC Prize 2024 Technical Report)
- https://arcprize.org/blog/oai-o3-pub-breakthrough
- https://arcprize.org/blog/2024-progress-arc-agi-pub
- https://github.com/epang080516/arc_agi
- https://jeremyberman.substack.com/
- Various blog posts and announcements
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
    dataset: str                 # v1_Semi_Private, v1_Public_Eval, etc.
    model_used: Optional[str]    # Underlying model (GPT-4o, Claude, etc.)
    source: str                  # Source URL or reference
    notes: Optional[str] = None


# Historical results database - manually compiled from sources
HISTORICAL_RESULTS = [
    # =========================================================================
    # 2020 - Icecuber (baseline)
    # =========================================================================
    ARCResult(
        name="Icecuber",
        score=20.0,
        cost_per_task=0.20,  # Estimated compute cost
        date=date(2020, 11, 1),
        dataset="v1_Semi_Private",
        model_used="Brute-force DSL",
        source="ARC Prize 2024 Technical Report",
        notes="First competition winner, brute-force program search"
    ),

    # =========================================================================
    # 2023 - MindsAI
    # =========================================================================
    ARCResult(
        name="MindsAI 2023",
        score=33.0,
        cost_per_task=0.50,  # Estimated
        date=date(2023, 11, 1),
        dataset="v1_Semi_Private",
        model_used="Custom",
        source="ARC Prize 2024 Technical Report",
        notes="End of 2023 competition"
    ),

    # =========================================================================
    # Mid-2024 - Ryan Greenblatt
    # =========================================================================
    ARCResult(
        name="Ryan Greenblatt",
        score=42.0,
        cost_per_task=400.0,  # Estimated from ~8000 programs/task with GPT-4o
        date=date(2024, 6, 1),
        dataset="v1_Public_Eval",
        model_used="GPT-4o",
        source="https://github.com/epang080516/arc_agi",
        notes="LLM-guided program synthesis, ~8000 programs/task"
    ),
    ARCResult(
        name="Ryan Greenblatt",
        score=43.0,
        cost_per_task=400.0,
        date=date(2024, 6, 1),
        dataset="v1_Semi_Private",
        model_used="GPT-4o",
        source="ARC Prize 2024 Technical Report",
        notes="2048 solution programs per task"
    ),

    # =========================================================================
    # Mid-2024 - Base model performance
    # =========================================================================
    ARCResult(
        name="GPT-4o (direct)",
        score=5.0,
        cost_per_task=0.05,
        date=date(2024, 5, 13),
        dataset="v1_Semi_Private",
        model_used="GPT-4o",
        source="ARC Prize 2024 Technical Report",
        notes="Direct prompting, no program synthesis"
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
        name="Claude 3.5 Sonnet (direct)",
        score=14.0,
        cost_per_task=0.058,
        date=date(2024, 6, 20),
        dataset="v1_Semi_Private",
        model_used="Claude 3.5 Sonnet",
        source="ARC Prize 2024 Technical Report",
        notes="Direct prompting"
    ),
    ARCResult(
        name="Claude 3.5 Sonnet (direct)",
        score=21.0,
        cost_per_task=0.058,
        date=date(2024, 6, 20),
        dataset="v1_Public_Eval",
        model_used="Claude 3.5 Sonnet",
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
    ),

    # =========================================================================
    # Sept 2024 - o1-preview
    # =========================================================================
    ARCResult(
        name="o1-preview",
        score=18.0,
        cost_per_task=0.50,  # ~10x longer than GPT-4o
        date=date(2024, 9, 12),
        dataset="v1_Semi_Private",
        model_used="o1-preview",
        source="ARC Prize 2024 Technical Report",
        notes="70 hours for 400 tasks vs 30 min for GPT-4o"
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
    # Nov 2024 - Kaggle competition winners
    # =========================================================================
    ARCResult(
        name="ARChitects (Kaggle)",
        score=53.5,
        cost_per_task=0.20,  # Constrained compute
        date=date(2024, 11, 3),
        dataset="v1_Semi_Private",
        model_used="TTT approach",
        source="ARC Prize 2024 Technical Report",
        notes="Kaggle winner, open source"
    ),
    ARCResult(
        name="MindsAI 2024",
        score=55.5,
        cost_per_task=0.30,  # Estimated
        date=date(2024, 11, 10),
        dataset="v1_Semi_Private",
        model_used="Custom",
        source="ARC Prize 2024 Technical Report",
        notes="Highest Kaggle score, not open sourced"
    ),

    # =========================================================================
    # Dec 2024 - Jeremy Berman
    # =========================================================================
    ARCResult(
        name="Jeremy Berman (Dec 2024)",
        score=53.6,
        cost_per_task=29.0,
        date=date(2024, 12, 1),
        dataset="v1_Semi_Private",
        model_used="Claude 3.5 Sonnet",
        source="https://github.com/epang080516/arc_agi",
        notes="Evolutionary test-time compute, 500 functions/task"
    ),
    ARCResult(
        name="Jeremy Berman (Dec 2024)",
        score=58.5,
        cost_per_task=29.0,
        date=date(2024, 12, 1),
        dataset="v1_Public_Eval",
        model_used="Claude 3.5 Sonnet",
        source="arcprize.org/blog/2024-progress-arc-agi-pub",
    ),
    ARCResult(
        name="Akyürek et al. (MIT TTT)",
        score=47.5,
        cost_per_task=5.0,  # Custom 8B model
        date=date(2024, 12, 1),
        dataset="v1_Semi_Private",
        model_used="8B custom",
        source="ARC Prize 2024 Technical Report",
        notes="Test-time training on 400k synthetic tasks"
    ),
    ARCResult(
        name="Akyürek et al. (MIT TTT)",
        score=62.8,
        cost_per_task=5.0,
        date=date(2024, 12, 1),
        dataset="v1_Public_Eval",
        model_used="8B custom",
        source="ARC Prize 2024 Technical Report",
    ),

    # =========================================================================
    # Dec 2024 - o3 preview
    # =========================================================================
    ARCResult(
        name="o3-preview (low compute)",
        score=75.7,
        cost_per_task=200.0,  # $200/task at retail
        date=date(2024, 12, 20),
        dataset="v1_Semi_Private",
        model_used="o3-preview",
        source="https://arcprize.org/blog/oai-o3-pub-breakthrough",
        notes="6 samples, 33.5M tokens"
    ),
    ARCResult(
        name="o3-preview (high compute)",
        score=87.5,
        cost_per_task=4560.0,  # $456k / 100 tasks
        date=date(2024, 12, 20),
        dataset="v1_Semi_Private",
        model_used="o3-preview",
        source="https://arcprize.org/blog/oai-o3-pub-breakthrough",
        notes="1024 samples, 5.7B tokens"
    ),
    ARCResult(
        name="o3-preview (low compute)",
        score=82.8,
        cost_per_task=167.0,
        date=date(2024, 12, 20),
        dataset="v1_Public_Eval",
        model_used="o3-preview",
        source="https://arcprize.org/blog/oai-o3-pub-breakthrough",
    ),
    ARCResult(
        name="o3-preview (high compute)",
        score=91.5,
        cost_per_task=1900.0,
        date=date(2024, 12, 20),
        dataset="v1_Public_Eval",
        model_used="o3-preview",
        source="https://arcprize.org/blog/oai-o3-pub-breakthrough",
    ),

    # =========================================================================
    # 2025 - More efficient approaches
    # =========================================================================
    ARCResult(
        name="Jeremy Berman (Sept 2025)",
        score=79.6,
        cost_per_task=8.42,
        date=date(2025, 9, 1),
        dataset="v1_Semi_Private",
        model_used="Unknown",
        source="jeremyberman.substack.com",
        notes="25x more efficient than o3"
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
        name="Product-of-Experts",
        score=71.6,
        cost_per_task=0.02,
        date=date(2025, 6, 1),
        dataset="v1_Semi_Private",
        model_used="Unknown",
        source="highlearningrate.substack.com",
        notes="Extremely efficient approach"
    ),
    ARCResult(
        name="LLM-assisted (Grok-4)",
        score=52.0,  # Estimated from context
        cost_per_task=2.56,
        date=date(2025, 7, 1),
        dataset="v1_Semi_Private",
        model_used="Grok-4",
        source="https://github.com/epang080516/arc_agi",
        notes="Only 10 LLM calls per task"
    ),

]


def get_results_by_dataset(dataset: str = "v1_Semi_Private") -> list[ARCResult]:
    """Get all results for a specific dataset"""
    return [r for r in HISTORICAL_RESULTS if r.dataset == dataset]


def print_historical_timeline():
    """Print chronological timeline of results"""
    results = sorted(HISTORICAL_RESULTS, key=lambda r: (r.date, r.dataset))

    print("=" * 100)
    print("HISTORICAL ARC-AGI RESULTS TIMELINE")
    print("=" * 100)
    print(f"\n{'Date':<12} {'Name':<30} {'Score':>7} {'Cost/Task':>12} {'Dataset':<20}")
    print("-" * 95)

    for r in results:
        print(f"{r.date.isoformat():<12} {r.name[:29]:<30} {r.score:>6.1f}% ${r.cost_per_task:>10.2f} {r.dataset:<20}")


def print_cost_evolution():
    """Print how costs have evolved for similar score levels"""
    print("\n" + "=" * 80)
    print("COST EVOLUTION BY SCORE BRACKET")
    print("=" * 80)

    brackets = [
        (40, 50, "40-50%"),
        (50, 60, "50-60%"),
        (70, 80, "70-80%"),
        (80, 100, "80%+"),
    ]

    for low, high, label in brackets:
        matches = [r for r in HISTORICAL_RESULTS
                   if low <= r.score < high and r.dataset == "v1_Semi_Private"]
        if matches:
            matches.sort(key=lambda r: r.date)
            print(f"\n{label} accuracy:")
            for r in matches:
                print(f"  {r.date.isoformat()}: {r.name[:25]:<25} ${r.cost_per_task:>8.2f}/task")


if __name__ == "__main__":
    print_historical_timeline()
    print_cost_evolution()
