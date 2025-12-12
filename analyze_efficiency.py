#!/usr/bin/env python3
"""
Analyze cost-efficiency trends in ARC-AGI leaderboard.

Key question: Are we finding smarter solutions, or just spending more?
- 45° angle (bottom-left to top-right) = buying performance with compute
- Horizontal progress = same cost, better results (actual improvement)
- Vertical progress = same results, lower cost (efficiency gains)
"""

import json
from pathlib import Path
from datetime import datetime
import matplotlib.pyplot as plt
import numpy as np
from scipy import stats

DATA_DIR = Path(__file__).parent


def load_data():
    with open(DATA_DIR / "evaluations.json") as f:
        evaluations = json.load(f)
    with open(DATA_DIR / "models.json") as f:
        models = json.load(f)
    return evaluations, {m["id"]: m for m in models}


def analyze_correlation(dataset_id: str = "v1_Semi_Private"):
    """Analyze correlation between cost and score"""
    evaluations, models = load_data()

    data = [
        {
            "model": e["modelId"],
            "score": e["score"] * 100,
            "cost": e["costPerTask"],
            "log_cost": np.log10(e["costPerTask"]) if e["costPerTask"] > 0 else None,
            "date": models.get(e["modelId"], {}).get("modelReleaseDate"),
            "provider": models.get(e["modelId"], {}).get("providerId", "Unknown"),
        }
        for e in evaluations
        if e["datasetId"] == dataset_id
        and e.get("display", True)
        and e["costPerTask"] > 0
        and e["score"] > 0
    ]

    scores = [d["score"] for d in data]
    log_costs = [d["log_cost"] for d in data]

    # Linear regression on log(cost) vs score
    slope, intercept, r_value, p_value, std_err = stats.linregress(log_costs, scores)

    print(f"\n{'=' * 70}")
    print(f"COST-EFFICIENCY ANALYSIS: {dataset_id}")
    print(f"{'=' * 70}")
    print(f"\nCorrelation (log cost vs score):")
    print(f"  R² = {r_value**2:.3f}")
    print(f"  Slope = {slope:.2f} (% score per 10x cost increase)")
    print(f"  p-value = {p_value:.2e}")

    # Interpretation
    print(f"\nInterpretation:")
    if r_value**2 > 0.5:
        print(f"  STRONG correlation: Higher scores strongly associated with higher costs")
        print(f"  → Every 10x increase in cost buys ~{slope:.1f}% more accuracy")
    elif r_value**2 > 0.25:
        print(f"  MODERATE correlation: Some relationship between cost and score")
    else:
        print(f"  WEAK correlation: Cost doesn't strongly predict score")

    return data, slope, r_value**2


def find_pareto_frontier(data):
    """Find Pareto-optimal solutions (best score for given cost)"""
    # Sort by cost
    sorted_data = sorted(data, key=lambda x: x["cost"])

    pareto = []
    best_score = -1

    for d in sorted_data:
        if d["score"] > best_score:
            pareto.append(d)
            best_score = d["score"]

    return pareto


def analyze_efficiency_over_time(dataset_id: str = "v1_Semi_Private"):
    """Check if newer models are more cost-efficient"""
    evaluations, models = load_data()

    data = []
    for e in evaluations:
        if e["datasetId"] != dataset_id or not e.get("display", True):
            continue
        if e["costPerTask"] <= 0 or e["score"] <= 0:
            continue

        model = models.get(e["modelId"], {})
        date_str = model.get("modelReleaseDate")
        if not date_str:
            continue

        date = datetime.fromisoformat(date_str.replace("Z", "+00:00"))

        data.append({
            "model": e["modelId"],
            "score": e["score"] * 100,
            "cost": e["costPerTask"],
            "efficiency": e["score"] * 100 / e["costPerTask"],  # score per dollar
            "date": date,
            "provider": model.get("providerId", "Unknown"),
        })

    if not data:
        print("No data with dates available")
        return

    # Sort by date
    data.sort(key=lambda x: x["date"])

    print(f"\n{'=' * 70}")
    print(f"EFFICIENCY OVER TIME: {dataset_id}")
    print(f"{'=' * 70}")

    # Group by quarter
    quarters = {}
    for d in data:
        q = f"{d['date'].year}-Q{(d['date'].month - 1) // 3 + 1}"
        if q not in quarters:
            quarters[q] = []
        quarters[q].append(d)

    print(f"\n{'Quarter':<12} {'Count':>6} {'Avg Score':>10} {'Avg Cost':>10} {'Avg Eff':>12} {'Best Eff':>12}")
    print("-" * 70)

    for q in sorted(quarters.keys()):
        items = quarters[q]
        avg_score = np.mean([d["score"] for d in items])
        avg_cost = np.mean([d["cost"] for d in items])
        avg_eff = np.mean([d["efficiency"] for d in items])
        best_eff = max(d["efficiency"] for d in items)
        print(f"{q:<12} {len(items):>6} {avg_score:>9.1f}% ${avg_cost:>9.2f} {avg_eff:>11.1f}%/$ {best_eff:>11.1f}%/$")

    return data


def plot_efficiency_analysis(dataset_id: str = "v1_Semi_Private", output_file: str = None):
    """Create comprehensive efficiency visualization"""
    data, slope, r_sq = analyze_correlation(dataset_id)
    pareto = find_pareto_frontier(data)

    fig, axes = plt.subplots(2, 2, figsize=(14, 12))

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

    # 1. Main scatter with regression line
    ax1 = axes[0, 0]
    for d in data:
        color = provider_colors.get(d["provider"], "#9CA3AF")
        ax1.scatter(d["cost"], d["score"], c=color, s=60, alpha=0.6)

    # Regression line
    x_line = np.logspace(-2, 2.5, 100)
    y_line = slope * np.log10(x_line) + (np.mean([d["score"] for d in data]) - slope * np.mean([d["log_cost"] for d in data]))
    ax1.plot(x_line, y_line, 'r--', linewidth=2, label=f'Trend (R²={r_sq:.2f})')

    ax1.set_xscale("log")
    ax1.set_xlabel("Cost per Task ($)")
    ax1.set_ylabel("Score (%)")
    ax1.set_title(f"Cost vs Score: {dataset_id}\n(R²={r_sq:.2f}, slope={slope:.1f}%/10x cost)")
    ax1.legend()
    ax1.grid(True, alpha=0.3)

    # 2. Pareto frontier
    ax2 = axes[0, 1]
    for d in data:
        color = provider_colors.get(d["provider"], "#9CA3AF")
        ax2.scatter(d["cost"], d["score"], c=color, s=60, alpha=0.4)

    # Plot Pareto frontier
    pareto_costs = [d["cost"] for d in pareto]
    pareto_scores = [d["score"] for d in pareto]
    ax2.step(pareto_costs, pareto_scores, where='post', color='red', linewidth=2, label='Pareto Frontier')
    ax2.scatter(pareto_costs, pareto_scores, c='red', s=100, zorder=5, edgecolors='white')

    for d in pareto:
        ax2.annotate(d["model"][:15], (d["cost"], d["score"]), fontsize=7,
                     xytext=(5, 5), textcoords="offset points")

    ax2.set_xscale("log")
    ax2.set_xlabel("Cost per Task ($)")
    ax2.set_ylabel("Score (%)")
    ax2.set_title("Pareto Frontier (Best Score at Each Cost Level)")
    ax2.legend()
    ax2.grid(True, alpha=0.3)

    # 3. Efficiency (score per dollar) distribution
    ax3 = axes[1, 0]
    efficiencies = [d["score"] / d["cost"] for d in data]
    ax3.hist(efficiencies, bins=30, edgecolor='black', alpha=0.7)
    ax3.axvline(np.median(efficiencies), color='red', linestyle='--', label=f'Median: {np.median(efficiencies):.1f}%/$')
    ax3.set_xlabel("Efficiency (% Score per $)")
    ax3.set_ylabel("Count")
    ax3.set_title("Distribution of Cost Efficiency")
    ax3.legend()

    # 4. Score vs Efficiency scatter
    ax4 = axes[1, 1]
    for d in data:
        eff = d["score"] / d["cost"]
        color = provider_colors.get(d["provider"], "#9CA3AF")
        ax4.scatter(eff, d["score"], c=color, s=60, alpha=0.6)

    ax4.set_xscale("log")
    ax4.set_xlabel("Efficiency (% Score per $)")
    ax4.set_ylabel("Score (%)")
    ax4.set_title("Score vs Efficiency\n(Top-right = best of both worlds)")
    ax4.grid(True, alpha=0.3)

    # Add quadrant labels
    ax4.axhline(50, color='gray', linestyle=':', alpha=0.5)
    ax4.axvline(100, color='gray', linestyle=':', alpha=0.5)

    plt.tight_layout()

    if output_file:
        plt.savefig(output_file, dpi=150, bbox_inches="tight")
        print(f"\nSaved to {output_file}")
    else:
        plt.show()


def print_best_efficiency(dataset_id: str = "v1_Semi_Private", top_n: int = 15):
    """Print models ranked by efficiency"""
    evaluations, models = load_data()

    data = [
        {
            "model": e["modelId"],
            "score": e["score"] * 100,
            "cost": e["costPerTask"],
            "efficiency": e["score"] * 100 / e["costPerTask"],
            "provider": models.get(e["modelId"], {}).get("providerId", "Unknown"),
        }
        for e in evaluations
        if e["datasetId"] == dataset_id
        and e.get("display", True)
        and e["costPerTask"] > 0
        and e["score"] > 0
    ]

    # Sort by efficiency
    data.sort(key=lambda x: -x["efficiency"])

    print(f"\n{'=' * 80}")
    print(f"TOP {top_n} MOST EFFICIENT MODELS: {dataset_id}")
    print(f"{'=' * 80}")
    print(f"{'Model':<40} {'Score':>8} {'Cost':>10} {'Efficiency':>15}")
    print("-" * 80)

    for d in data[:top_n]:
        print(f"{d['model']:<40} {d['score']:>7.1f}% ${d['cost']:>9.2f} {d['efficiency']:>13.1f} %/$")


if __name__ == "__main__":
    import sys

    dataset = sys.argv[1] if len(sys.argv) > 1 else "v1_Semi_Private"
    output = sys.argv[2] if len(sys.argv) > 2 else None

    analyze_correlation(dataset)
    print_best_efficiency(dataset)
    analyze_efficiency_over_time(dataset)
    plot_efficiency_analysis(dataset, output or f"efficiency_{dataset}.png")
