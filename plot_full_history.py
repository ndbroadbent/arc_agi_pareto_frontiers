#!/usr/bin/env python3
"""
Full Historical ARC-AGI Analysis

Combines official leaderboard data with manually compiled historical results
to show the TRUE efficiency trajectory over time.
"""

import json
from pathlib import Path
from datetime import date, datetime

import matplotlib.pyplot as plt
import matplotlib.dates as mdates
import numpy as np
from scipy import stats

from historical_arc_results import HISTORICAL_RESULTS, ARCResult

DATA_DIR = Path(__file__).parent


def load_official_data():
    """Load official leaderboard data"""
    with open(DATA_DIR / "evaluations.json") as f:
        evaluations = json.load(f)
    with open(DATA_DIR / "models.json") as f:
        models = {m["id"]: m for m in json.load(f)}
    return evaluations, models


def get_combined_data(dataset: str = "v1_Semi_Private"):
    """Combine historical and official data"""
    # Start with historical data
    data = []
    for r in HISTORICAL_RESULTS:
        if r.dataset == dataset:
            data.append({
                "name": r.name,
                "score": r.score,
                "cost": r.cost_per_task,
                "date": r.date,
                "source": "historical",
                "model": r.model_used or "Unknown",
            })

    # Add official data (avoiding duplicates by name)
    historical_names = {d["name"].lower() for d in data}
    evaluations, models = load_official_data()

    for e in evaluations:
        if e["datasetId"] != dataset:
            continue
        if not e.get("display", True):
            continue
        if e["costPerTask"] <= 0 or e["score"] <= 0:
            continue

        name = e["modelId"]
        if name.lower() in historical_names:
            continue

        model = models.get(name, {})
        date_str = model.get("modelReleaseDate")
        if date_str:
            result_date = datetime.fromisoformat(date_str.replace("Z", "+00:00")).date()
        else:
            result_date = date(2025, 1, 1)  # Default for unknown dates

        data.append({
            "name": name,
            "score": e["score"] * 100,
            "cost": e["costPerTask"],
            "date": result_date,
            "source": "official",
            "model": model.get("providerId", "Unknown"),
        })

    return data


def plot_full_history(dataset: str = "v1_Semi_Private", output_file: str = None):
    """Create comprehensive visualization of ARC-AGI progress"""
    data = get_combined_data(dataset)

    fig, axes = plt.subplots(2, 2, figsize=(16, 12))

    # Color scheme
    colors = {
        "historical": "#E11D48",  # Red for historical
        "official": "#3B82F6",    # Blue for official
    }

    # =========================================================================
    # 1. Score vs Cost scatter (log scale)
    # =========================================================================
    ax1 = axes[0, 0]
    for d in data:
        color = colors[d["source"]]
        size = 100 if d["source"] == "historical" else 40
        alpha = 0.9 if d["source"] == "historical" else 0.5
        ax1.scatter(d["cost"], d["score"], c=color, s=size, alpha=alpha)

    # Label key historical points
    key_points = ["Ryan Greenblatt", "o3-preview (high compute)", "o3-preview (low compute)",
                  "Jeremy Berman (Sept 2025)", "Product-of-Experts", "Human Panel", "Icecuber"]
    for d in data:
        if any(kp in d["name"] for kp in key_points):
            ax1.annotate(
                d["name"][:20],
                (d["cost"], d["score"]),
                fontsize=8,
                xytext=(5, 5),
                textcoords="offset points",
            )

    # Regression line
    log_costs = [np.log10(d["cost"]) for d in data]
    scores = [d["score"] for d in data]
    slope, intercept, r_value, _, _ = stats.linregress(log_costs, scores)

    x_line = np.logspace(-2, 4, 100)
    y_line = slope * np.log10(x_line) + intercept
    ax1.plot(x_line, y_line, 'k--', linewidth=2, alpha=0.5, label=f'Trend (R²={r_value**2:.2f})')

    ax1.set_xscale("log")
    ax1.set_xlabel("Cost per Task ($)", fontsize=11)
    ax1.set_ylabel("Score (%)", fontsize=11)
    ax1.set_title(f"Score vs Cost (Full History)\nR²={r_value**2:.2f}, slope={slope:.1f}%/10x", fontsize=12)
    ax1.legend()
    ax1.grid(True, alpha=0.3)
    ax1.set_xlim(0.01, 10000)

    # =========================================================================
    # 2. Score over time
    # =========================================================================
    ax2 = axes[0, 1]
    for d in data:
        color = colors[d["source"]]
        size = 80 if d["source"] == "historical" else 30
        ax2.scatter(d["date"], d["score"], c=color, s=size, alpha=0.7)

    ax2.set_xlabel("Date", fontsize=11)
    ax2.set_ylabel("Score (%)", fontsize=11)
    ax2.set_title("Score Over Time", fontsize=12)
    ax2.xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m'))
    ax2.xaxis.set_major_locator(mdates.MonthLocator(interval=6))
    plt.setp(ax2.xaxis.get_majorticklabels(), rotation=45, ha='right')
    ax2.grid(True, alpha=0.3)

    # =========================================================================
    # 3. Cost over time (showing dramatic drops)
    # =========================================================================
    ax3 = axes[1, 0]
    for d in data:
        color = colors[d["source"]]
        size = 80 if d["source"] == "historical" else 30
        ax3.scatter(d["date"], d["cost"], c=color, s=size, alpha=0.7)

    ax3.set_yscale("log")
    ax3.set_xlabel("Date", fontsize=11)
    ax3.set_ylabel("Cost per Task ($)", fontsize=11)
    ax3.set_title("Cost Over Time (Log Scale)\nShowing Dramatic Cost Reductions", fontsize=12)
    ax3.xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m'))
    ax3.xaxis.set_major_locator(mdates.MonthLocator(interval=6))
    plt.setp(ax3.xaxis.get_majorticklabels(), rotation=45, ha='right')
    ax3.grid(True, alpha=0.3)

    # =========================================================================
    # 4. Efficiency (score per $) over time
    # =========================================================================
    ax4 = axes[1, 1]
    for d in data:
        efficiency = d["score"] / d["cost"]
        color = colors[d["source"]]
        size = 80 if d["source"] == "historical" else 30
        ax4.scatter(d["date"], efficiency, c=color, s=size, alpha=0.7)

    ax4.set_yscale("log")
    ax4.set_xlabel("Date", fontsize=11)
    ax4.set_ylabel("Efficiency (% per $)", fontsize=11)
    ax4.set_title("Efficiency Over Time\n(Higher = More Score Per Dollar)", fontsize=12)
    ax4.xaxis.set_major_formatter(mdates.DateFormatter('%Y-%m'))
    ax4.xaxis.set_major_locator(mdates.MonthLocator(interval=6))
    plt.setp(ax4.xaxis.get_majorticklabels(), rotation=45, ha='right')
    ax4.grid(True, alpha=0.3)

    # Legend
    from matplotlib.lines import Line2D
    legend_elements = [
        Line2D([0], [0], marker='o', color='w', markerfacecolor=colors["historical"],
               markersize=12, label='Historical (manually compiled)'),
        Line2D([0], [0], marker='o', color='w', markerfacecolor=colors["official"],
               markersize=8, label='Official leaderboard'),
    ]
    fig.legend(handles=legend_elements, loc='upper center', ncol=2, fontsize=10,
               bbox_to_anchor=(0.5, 0.02))

    plt.suptitle(f"ARC-AGI Full Historical Analysis: {dataset}", fontsize=14, y=1.02)
    plt.tight_layout()

    if output_file:
        plt.savefig(output_file, dpi=150, bbox_inches="tight")
        print(f"Saved to {output_file}")
    else:
        plt.show()


def plot_pareto_evolution(dataset: str = "v1_Semi_Private", output_file: str = None):
    """Show how the Pareto frontier has evolved over time"""
    data = get_combined_data(dataset)

    # Group by time periods
    periods = [
        (date(2020, 1, 1), date(2024, 1, 1), "2020-2023", "#9CA3AF"),
        (date(2024, 1, 1), date(2024, 7, 1), "Early 2024", "#F59E0B"),
        (date(2024, 7, 1), date(2025, 1, 1), "Late 2024", "#EF4444"),
        (date(2025, 1, 1), date(2026, 1, 1), "2025", "#10B981"),
    ]

    fig, ax = plt.subplots(figsize=(12, 8))

    for start, end, label, color in periods:
        period_data = [d for d in data if start <= d["date"] < end]
        if not period_data:
            continue

        costs = [d["cost"] for d in period_data]
        scores = [d["score"] for d in period_data]
        ax.scatter(costs, scores, c=color, s=60, alpha=0.7, label=label)

        # Draw Pareto frontier for this period
        sorted_data = sorted(period_data, key=lambda x: x["cost"])
        pareto = []
        best_score = -1
        for d in sorted_data:
            if d["score"] > best_score:
                pareto.append(d)
                best_score = d["score"]

        if len(pareto) > 1:
            pareto_costs = [d["cost"] for d in pareto]
            pareto_scores = [d["score"] for d in pareto]
            ax.step(pareto_costs, pareto_scores, where='post', color=color,
                    linewidth=2, linestyle='--', alpha=0.7)

    ax.set_xscale("log")
    ax.set_xlabel("Cost per Task ($)", fontsize=12)
    ax.set_ylabel("Score (%)", fontsize=12)
    ax.set_title(f"Pareto Frontier Evolution: {dataset}\n(How the best score-per-cost has improved)", fontsize=14)
    ax.legend(loc="lower right", fontsize=10)
    ax.grid(True, alpha=0.3)
    ax.set_xlim(0.01, 10000)
    ax.set_ylim(0, 105)

    # Add key annotations
    key_improvements = [
        ("Greenblatt\n$400→$5 for 40%", 400, 43, 5, 47),
        ("o3→Berman\n$200→$8 for 75%+", 200, 76, 8, 80),
    ]

    plt.tight_layout()

    if output_file:
        plt.savefig(output_file, dpi=150, bbox_inches="tight")
        print(f"Saved to {output_file}")
    else:
        plt.show()


def print_efficiency_gains():
    """Print summary of efficiency improvements"""
    print("\n" + "=" * 80)
    print("KEY EFFICIENCY IMPROVEMENTS (ARC-AGI-1 Semi-Private)")
    print("=" * 80)

    comparisons = [
        ("40-50% bracket", "Ryan Greenblatt", 400, 43, "Akyürek TTT", 5, 47.5),
        ("50-60% bracket", "Jeremy Berman Dec", 29, 53.6, "Grok-4 approach", 2.56, 52),
        ("70-80% bracket", "o3 low compute", 200, 75.7, "Product-of-Experts", 0.02, 71.6),
        ("75-80% bracket", "o3 low compute", 200, 75.7, "Jeremy Sept 2025", 8.42, 79.6),
    ]

    for bracket, old_name, old_cost, old_score, new_name, new_cost, new_score in comparisons:
        improvement = old_cost / new_cost
        print(f"\n{bracket}:")
        print(f"  OLD: {old_name:<25} ${old_cost:>8.2f}/task  {old_score:>5.1f}%")
        print(f"  NEW: {new_name:<25} ${new_cost:>8.2f}/task  {new_score:>5.1f}%")
        print(f"  → {improvement:,.0f}x cheaper for similar accuracy!")


if __name__ == "__main__":
    import sys

    dataset = sys.argv[1] if len(sys.argv) > 1 else "v1_Semi_Private"

    print_efficiency_gains()
    plot_full_history(dataset, f"full_history_{dataset}.png")
    plot_pareto_evolution(dataset, f"pareto_evolution_{dataset}.png")
