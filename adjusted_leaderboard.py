#!/usr/bin/env python3
"""
ARC-AGI Leaderboard with Properly Adjusted Costs

The official leaderboard shows SNAPSHOT costs from when results were achieved.
This script normalizes all costs to TODAY's API pricing to show the true
efficiency trajectory.

Key insight: A solution that cost $400/task in 2023 might cost $50/task today
due to API price drops - but the leaderboard doesn't reflect this.
"""

import json
from pathlib import Path
from datetime import date, datetime
from typing import Any

import matplotlib.pyplot as plt
import numpy as np
from scipy import stats

from historical_pricing import (
    map_model_to_family,
    calculate_price_multiplier,
    get_price_at_date,
    get_current_price,
)

DATA_DIR = Path(__file__).parent


def load_data():
    """Load evaluations and models data"""
    with open(DATA_DIR / "evaluations.json") as f:
        evaluations = json.load(f)
    with open(DATA_DIR / "models.json") as f:
        models = json.load(f)
    return evaluations, {m["id"]: m for m in models}


def parse_date(date_str: str | None) -> date | None:
    """Parse ISO date string to date object"""
    if not date_str:
        return None
    try:
        return datetime.fromisoformat(date_str.replace("Z", "+00:00")).date()
    except (ValueError, AttributeError):
        return None


def adjust_cost(
    model_id: str,
    original_cost: float,
    result_date: date | None,
) -> tuple[float, float, str | None]:
    """
    Adjust a historical cost to current API pricing.

    Returns: (adjusted_cost, multiplier, model_family)
    """
    model_family = map_model_to_family(model_id)

    if not model_family or not result_date:
        return original_cost, 1.0, model_family

    multiplier = calculate_price_multiplier(model_family, result_date)

    # Adjusted cost = what it would cost TODAY
    adjusted_cost = original_cost / multiplier

    return adjusted_cost, multiplier, model_family


def analyze_leaderboard(dataset_id: str = "v1_Semi_Private"):
    """Analyze leaderboard with adjusted costs"""
    evaluations, models = load_data()

    print(f"\n{'=' * 100}")
    print(f"ADJUSTED COST ANALYSIS: {dataset_id}")
    print(f"{'=' * 100}")

    data = []
    for e in evaluations:
        if e["datasetId"] != dataset_id:
            continue
        if not e.get("display", True):
            continue
        if e["costPerTask"] <= 0 or e["score"] <= 0:
            continue

        model = models.get(e["modelId"], {})
        result_date = parse_date(model.get("modelReleaseDate"))

        adjusted_cost, multiplier, family = adjust_cost(
            e["modelId"],
            e["costPerTask"],
            result_date,
        )

        data.append({
            "model": e["modelId"],
            "score": e["score"] * 100,
            "original_cost": e["costPerTask"],
            "adjusted_cost": adjusted_cost,
            "multiplier": multiplier,
            "family": family,
            "date": result_date,
            "provider": model.get("providerId", "Unknown"),
        })

    # Sort by score descending
    data.sort(key=lambda x: -x["score"])

    print(f"\n{'Model':<40} {'Score':>7} {'Original':>11} {'Adjusted':>11} {'Mult':>6} {'Family':<20}")
    print("-" * 105)

    for d in data[:40]:
        family = d["family"] or "?"
        print(
            f"{d['model'][:39]:<40} "
            f"{d['score']:>6.1f}% "
            f"${d['original_cost']:>9.2f} "
            f"${d['adjusted_cost']:>9.2f} "
            f"{d['multiplier']:>5.1f}x "
            f"{family[:19]:<20}"
        )

    return data


def plot_adjusted_comparison(dataset_id: str = "v1_Semi_Private", output_file: str | None = None):
    """Create side-by-side comparison of original vs adjusted costs"""
    evaluations, models = load_data()

    data = []
    for e in evaluations:
        if e["datasetId"] != dataset_id:
            continue
        if not e.get("display", True):
            continue
        if e["costPerTask"] <= 0 or e["score"] <= 0:
            continue

        model = models.get(e["modelId"], {})
        result_date = parse_date(model.get("modelReleaseDate"))
        adjusted_cost, multiplier, family = adjust_cost(e["modelId"], e["costPerTask"], result_date)

        data.append({
            "model": e["modelId"],
            "score": e["score"] * 100,
            "original_cost": e["costPerTask"],
            "adjusted_cost": adjusted_cost,
            "multiplier": multiplier,
            "provider": model.get("providerId", "Unknown"),
        })

    # Color by provider
    provider_colors = {
        "Anthropic": "#D97706",
        "OpenAI": "#10B981",
        "Google": "#3B82F6",
        "xAI": "#8B5CF6",
        "Human": "#6B7280",
        "ARC Prize 2024": "#EF4444",
        "ARC Prize 2025": "#F59E0B",
    }

    fig, axes = plt.subplots(1, 2, figsize=(16, 7))

    # Calculate regression for both
    orig_log_costs = [np.log10(d["original_cost"]) for d in data]
    adj_log_costs = [np.log10(d["adjusted_cost"]) for d in data]
    scores = [d["score"] for d in data]

    orig_slope, orig_int, orig_r, _, _ = stats.linregress(orig_log_costs, scores)
    adj_slope, adj_int, adj_r, _, _ = stats.linregress(adj_log_costs, scores)

    for ax, cost_key, title, slope, r_val in [
        (axes[0], "original_cost", "Original (Snapshot) Costs", orig_slope, orig_r),
        (axes[1], "adjusted_cost", "Adjusted (Current API) Costs", adj_slope, adj_r),
    ]:
        for d in data:
            color = provider_colors.get(d["provider"], "#9CA3AF")
            ax.scatter(d[cost_key], d["score"], c=color, s=60, alpha=0.7)

        # Regression line
        x_line = np.logspace(-2, 2.5, 100)
        mean_score = np.mean(scores)
        mean_log_cost = np.mean([np.log10(d[cost_key]) for d in data])
        y_line = slope * np.log10(x_line) + (mean_score - slope * mean_log_cost)
        ax.plot(x_line, y_line, 'r--', linewidth=2, alpha=0.7)

        ax.set_xscale("log")
        ax.set_xlabel("Cost per Task ($)", fontsize=11)
        ax.set_ylabel("Score (%)", fontsize=11)
        ax.set_title(f"{title}\nR²={r_val**2:.3f}, slope={slope:.1f}%/10x", fontsize=12)
        ax.grid(True, alpha=0.3)
        ax.set_xlim(0.01, 500)
        ax.set_ylim(0, 105)

    # Legend
    legend_elements = [
        plt.scatter([], [], c=color, s=60, label=provider, alpha=0.7)
        for provider, color in provider_colors.items()
        if any(d["provider"] == provider for d in data)
    ]
    axes[0].legend(handles=legend_elements, loc="upper left", fontsize=9)

    plt.suptitle(f"ARC-AGI Leaderboard: {dataset_id}\nCost Adjustment for API Price Drops", fontsize=14, y=1.02)
    plt.tight_layout()

    if output_file:
        plt.savefig(output_file, dpi=150, bbox_inches="tight")
        print(f"\nSaved to {output_file}")
    else:
        plt.show()

    # Print summary
    print(f"\n{'=' * 60}")
    print("REGRESSION COMPARISON")
    print(f"{'=' * 60}")
    print(f"Original costs: R²={orig_r**2:.3f}, slope={orig_slope:.1f}%/10x cost")
    print(f"Adjusted costs: R²={adj_r**2:.3f}, slope={adj_slope:.1f}%/10x cost")
    print(f"\nInterpretation:")
    if adj_r**2 < orig_r**2:
        print("  → Adjusted R² is LOWER, meaning cost explains LESS of the variance")
        print("  → Some 'expensive' solutions were just run when APIs cost more")
    else:
        print("  → Adjusted R² is similar or higher")
        print("  → The cost-performance relationship holds even after adjustment")

    return data


def plot_efficiency_trajectory(dataset_id: str = "v1_Semi_Private", output_file: str | None = None):
    """Plot efficiency (score/$) over time to see if we're getting smarter"""
    evaluations, models = load_data()

    data = []
    for e in evaluations:
        if e["datasetId"] != dataset_id:
            continue
        if not e.get("display", True):
            continue
        if e["costPerTask"] <= 0 or e["score"] <= 0:
            continue

        model = models.get(e["modelId"], {})
        result_date = parse_date(model.get("modelReleaseDate"))
        if not result_date:
            continue

        adjusted_cost, multiplier, _ = adjust_cost(e["modelId"], e["costPerTask"], result_date)

        data.append({
            "model": e["modelId"],
            "score": e["score"] * 100,
            "original_cost": e["costPerTask"],
            "adjusted_cost": adjusted_cost,
            "original_efficiency": e["score"] * 100 / e["costPerTask"],
            "adjusted_efficiency": e["score"] * 100 / adjusted_cost,
            "date": result_date,
            "provider": model.get("providerId", "Unknown"),
        })

    data.sort(key=lambda x: x["date"])

    fig, axes = plt.subplots(2, 2, figsize=(14, 10))

    # Color by provider
    provider_colors = {
        "Anthropic": "#D97706",
        "OpenAI": "#10B981",
        "Google": "#3B82F6",
        "xAI": "#8B5CF6",
        "Human": "#6B7280",
        "ARC Prize 2024": "#EF4444",
        "ARC Prize 2025": "#F59E0B",
    }

    # 1. Score over time
    ax1 = axes[0, 0]
    for d in data:
        color = provider_colors.get(d["provider"], "#9CA3AF")
        ax1.scatter(d["date"], d["score"], c=color, s=40, alpha=0.6)
    ax1.set_xlabel("Date")
    ax1.set_ylabel("Score (%)")
    ax1.set_title("Score Over Time")
    ax1.grid(True, alpha=0.3)

    # 2. Adjusted cost over time
    ax2 = axes[0, 1]
    for d in data:
        color = provider_colors.get(d["provider"], "#9CA3AF")
        ax2.scatter(d["date"], d["adjusted_cost"], c=color, s=40, alpha=0.6)
    ax2.set_xlabel("Date")
    ax2.set_ylabel("Cost per Task ($) - Adjusted")
    ax2.set_yscale("log")
    ax2.set_title("Adjusted Cost Over Time")
    ax2.grid(True, alpha=0.3)

    # 3. Original vs Adjusted efficiency comparison
    ax3 = axes[1, 0]
    dates = [d["date"] for d in data]
    orig_eff = [d["original_efficiency"] for d in data]
    adj_eff = [d["adjusted_efficiency"] for d in data]
    ax3.scatter(dates, orig_eff, c='blue', s=30, alpha=0.5, label='Original')
    ax3.scatter(dates, adj_eff, c='red', s=30, alpha=0.5, label='Adjusted')
    ax3.set_xlabel("Date")
    ax3.set_ylabel("Efficiency (%/$)")
    ax3.set_yscale("log")
    ax3.set_title("Efficiency Over Time\n(Red=Adjusted, Blue=Original)")
    ax3.legend()
    ax3.grid(True, alpha=0.3)

    # 4. Adjusted scatter with Pareto frontier
    ax4 = axes[1, 1]
    for d in data:
        color = provider_colors.get(d["provider"], "#9CA3AF")
        ax4.scatter(d["adjusted_cost"], d["score"], c=color, s=40, alpha=0.6)

    # Pareto frontier
    sorted_data = sorted(data, key=lambda x: x["adjusted_cost"])
    pareto = []
    best_score = -1
    for d in sorted_data:
        if d["score"] > best_score:
            pareto.append(d)
            best_score = d["score"]

    if pareto:
        ax4.step(
            [d["adjusted_cost"] for d in pareto],
            [d["score"] for d in pareto],
            where='post', color='red', linewidth=2, label='Pareto Frontier'
        )

    ax4.set_xscale("log")
    ax4.set_xlabel("Adjusted Cost per Task ($)")
    ax4.set_ylabel("Score (%)")
    ax4.set_title("Score vs Adjusted Cost\n(Pareto Frontier in Red)")
    ax4.grid(True, alpha=0.3)

    plt.suptitle(f"Efficiency Analysis: {dataset_id}", fontsize=14)
    plt.tight_layout()

    if output_file:
        plt.savefig(output_file, dpi=150, bbox_inches="tight")
        print(f"\nSaved to {output_file}")
    else:
        plt.show()


if __name__ == "__main__":
    import sys

    dataset = sys.argv[1] if len(sys.argv) > 1 else "v1_Semi_Private"

    analyze_leaderboard(dataset)
    plot_adjusted_comparison(dataset, f"adjusted_{dataset}.png")
    plot_efficiency_trajectory(dataset, f"trajectory_{dataset}.png")
