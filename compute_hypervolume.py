#!/usr/bin/env python3
"""
Compute Hypervolume Indicator for ARC-AGI Pareto Frontiers

The hypervolume measures the "volume" of objective space dominated by a Pareto front.
Larger hypervolume = better frontier (more score per cost).

For 2D (score vs cost), this is the area under/left of the Pareto frontier.
"""

from datetime import date
from dataclasses import dataclass
from typing import Optional
import numpy as np
import matplotlib.pyplot as plt
import matplotlib.patches as patches
from matplotlib.colors import to_rgba

from historical_arc_results import HISTORICAL_RESULTS, ARCResult
from plot_full_history import get_combined_data


def get_all_results(dataset: str = "v1_Semi_Private") -> list[ARCResult]:
    """Get combined historical + official leaderboard results as ARCResult objects"""
    combined = get_combined_data(dataset)
    results = []
    for d in combined:
        results.append(ARCResult(
            name=d["name"],
            score=d["score"],
            cost_per_task=d["cost"],
            date=d["date"],
            dataset=dataset,
            model_used=d.get("model", "Unknown"),
            source=d["source"],
            notes=None
        ))
    return results


def compute_2d_hypervolume(points: list[tuple[float, float]], ref_point: tuple[float, float]) -> float:
    """
    Compute 2D hypervolume for (cost, score) points.

    We want to MAXIMIZE score and MINIMIZE cost, so we compute the area
    dominated by the Pareto front relative to a reference point.

    Args:
        points: List of (cost, score) tuples
        ref_point: Reference point (max_cost, min_score) - the "worst" point

    Returns:
        Hypervolume (area dominated by the Pareto front)
    """
    if not points:
        return 0.0

    # Filter to points that dominate the reference point
    # A point (c, s) dominates ref (rc, rs) if c <= rc AND s >= rs
    valid_points = [(c, s) for c, s in points if c <= ref_point[0] and s >= ref_point[1]]

    if not valid_points:
        return 0.0

    # Sort by cost (ascending)
    sorted_points = sorted(valid_points, key=lambda x: x[0])

    # Compute Pareto front (non-dominated points)
    pareto = []
    best_score = -float('inf')
    for cost, score in sorted_points:
        if score > best_score:
            pareto.append((cost, score))
            best_score = score

    # Compute hypervolume (area)
    # For each Pareto point, add rectangle from that point to the reference
    hypervolume = 0.0
    prev_cost = 0  # Start from cost=0

    for i, (cost, score) in enumerate(pareto):
        # Width of this segment
        if i == 0:
            width = cost - 0  # From 0 to first point
        else:
            width = cost - pareto[i-1][0]

        # For the area calculation, we use log scale for cost
        # This makes more sense for comparing across orders of magnitude
        pass

    # Simpler approach: use the step function area
    # Each point contributes area = (next_cost - this_cost) * (this_score - ref_score)
    pareto.append((ref_point[0], pareto[-1][1]))  # Extend to reference cost

    hypervolume = 0.0
    for i in range(len(pareto) - 1):
        cost1, score1 = pareto[i]
        cost2, score2 = pareto[i + 1]
        # Rectangle width (in log space for better comparison)
        width = np.log10(cost2) - np.log10(max(cost1, 0.001))
        # Rectangle height
        height = score1 - ref_point[1]
        hypervolume += width * height

    return hypervolume


def analyze_hypervolume_evolution(dataset: str = "v1_Semi_Private"):
    """Compute hypervolume for different time periods"""

    # Get combined historical + official leaderboard data
    results = get_all_results(dataset)

    # Reference point (worst case): highest cost, lowest score
    ref_cost = 10000  # $10k per task
    ref_score = 0     # 0% score
    ref_point = (ref_cost, ref_score)

    # Time periods
    periods = [
        ("2020-2023", date(2020, 1, 1), date(2024, 1, 1)),
        ("Early 2024 (Jan-Jun)", date(2024, 1, 1), date(2024, 7, 1)),
        ("Late 2024 (Jul-Dec)", date(2024, 7, 1), date(2025, 1, 1)),
        ("2025", date(2025, 1, 1), date(2026, 1, 1)),
        ("Cumulative to end 2024", date(2020, 1, 1), date(2025, 1, 1)),
        ("Cumulative to 2025", date(2020, 1, 1), date(2026, 1, 1)),
    ]

    print("=" * 70)
    print(f"HYPERVOLUME EVOLUTION: {dataset}")
    print("=" * 70)
    print(f"\nReference point: (${ref_cost}/task, {ref_score}%)")
    print("Higher hypervolume = better Pareto frontier\n")

    print(f"{'Period':<30} {'Points':>8} {'Hypervolume':>15} {'Change':>12}")
    print("-" * 70)

    prev_hv = None
    for name, start, end in periods:
        period_results = [r for r in results if start <= r.date < end]

        # For cumulative, include all results up to end date
        if "Cumulative" in name:
            period_results = [r for r in results if r.date < end]

        if not period_results:
            print(f"{name:<30} {'N/A':>8}")
            continue

        points = [(r.cost_per_task, r.score) for r in period_results]
        hv = compute_2d_hypervolume(points, ref_point)

        change = ""
        if prev_hv is not None and "Cumulative" not in name:
            if hv > prev_hv:
                pct = (hv - prev_hv) / prev_hv * 100 if prev_hv > 0 else 0
                change = f"+{pct:.0f}%"

        print(f"{name:<30} {len(period_results):>8} {hv:>15.1f} {change:>12}")

        if "Cumulative" not in name:
            prev_hv = hv

    print("\n" + "=" * 70)
    print("INTERPRETATION")
    print("=" * 70)
    print("""
The hypervolume measures the area dominated by the Pareto frontier.
Increasing hypervolume means the frontier is shifting LEFT (cheaper) and UP (better).

Technical Change (TC) = frontier shift = NEW approaches discovered
Efficiency Change (EC) = catching up to frontier = better implementation

What we see:
- The frontier shifts dramatically leftward from 2024 to 2025
- This represents REAL technical progress, not just scaling
- Key innovations: TTT, evolutionary compute, Product-of-Experts
""")


def compute_frontier_velocity():
    """Compute how fast the Pareto frontier is moving"""
    print("\n" + "=" * 70)
    print("FRONTIER VELOCITY (Cost reduction at fixed score levels)")
    print("=" * 70)

    results = get_all_results("v1_Semi_Private")

    # For each score bracket, find cheapest solution over time
    brackets = [
        (40, 50, "40-50%"),
        (50, 60, "50-60%"),
        (70, 80, "70-80%"),
    ]

    for low, high, label in brackets:
        bracket_results = [r for r in results if low <= r.score < high]
        if len(bracket_results) < 2:
            continue

        bracket_results.sort(key=lambda r: r.date)

        # Find first and latest achieving this bracket
        first = bracket_results[0]

        # Find cheapest
        cheapest = min(bracket_results, key=lambda r: r.cost_per_task)

        if first.cost_per_task > cheapest.cost_per_task:
            days = (cheapest.date - first.date).days
            cost_reduction = first.cost_per_task / cheapest.cost_per_task

            print(f"\n{label}:")
            print(f"  First: {first.name[:25]:<25} {first.date} ${first.cost_per_task:.2f}")
            print(f"  Best:  {cheapest.name[:25]:<25} {cheapest.date} ${cheapest.cost_per_task:.2f}")
            print(f"  → {cost_reduction:.0f}x cost reduction in {days} days")
            print(f"  → {cost_reduction ** (365/days):.1f}x per year (annualized)")


def get_pareto_front(points: list[tuple[float, float]]) -> list[tuple[float, float]]:
    """Extract Pareto front from points (minimizing cost, maximizing score)"""
    if not points:
        return []

    sorted_points = sorted(points, key=lambda x: x[0])
    pareto = []
    best_score = -float('inf')

    for cost, score in sorted_points:
        if score > best_score:
            pareto.append((cost, score))
            best_score = score

    return pareto


def plot_hypervolume_visualization(dataset: str = "v1_Semi_Private", output_file: str = None):
    """
    Create a multi-panel visualization of hypervolume evolution.
    """
    results = get_all_results(dataset)

    ref_cost = 10000
    ref_score = 0
    ref_point = (ref_cost, ref_score)

    # Define periods with colors
    periods = [
        ("2020-2023", date(2020, 1, 1), date(2024, 1, 1), "#9CA3AF", "gray"),
        ("Early 2024", date(2024, 1, 1), date(2024, 7, 1), "#F59E0B", "orange"),
        ("Late 2024", date(2024, 7, 1), date(2025, 1, 1), "#EF4444", "red"),
        ("2025", date(2025, 1, 1), date(2026, 1, 1), "#10B981", "green"),
    ]

    fig = plt.figure(figsize=(16, 10))

    # Create grid: 2 rows, left side has stacked panels, right side has big summary
    gs = fig.add_gridspec(2, 3, width_ratios=[1, 1, 1.5], hspace=0.3, wspace=0.3)

    # =========================================================================
    # Panel 1-4: Individual period hypervolumes (top-left 2x2)
    # =========================================================================
    period_axes = [
        fig.add_subplot(gs[0, 0]),
        fig.add_subplot(gs[0, 1]),
        fig.add_subplot(gs[1, 0]),
        fig.add_subplot(gs[1, 1]),
    ]

    hypervolumes = []

    for idx, (name, start, end, color, cname) in enumerate(periods):
        ax = period_axes[idx]

        # Get cumulative results up to this period's end
        cumulative_results = [r for r in results if r.date < end]
        period_only = [r for r in results if start <= r.date < end]

        if not cumulative_results:
            ax.set_title(f"{name}\nNo data")
            continue

        # Plot all cumulative points
        for r in cumulative_results:
            if r in period_only:
                ax.scatter(r.cost_per_task, r.score, c=color, s=80, zorder=5, edgecolors='white', linewidth=1)
            else:
                ax.scatter(r.cost_per_task, r.score, c='lightgray', s=40, alpha=0.5, zorder=3)

        # Get Pareto front
        points = [(r.cost_per_task, r.score) for r in cumulative_results]
        pareto = get_pareto_front(points)

        if pareto:
            # Draw Pareto frontier
            pareto_x = [p[0] for p in pareto] + [ref_cost]
            pareto_y = [p[1] for p in pareto] + [pareto[-1][1]]
            ax.step(pareto_x, pareto_y, where='post', color=color, linewidth=2.5, zorder=4)

            # Shade hypervolume area
            for i in range(len(pareto)):
                x1 = pareto[i][0]
                x2 = pareto[i + 1][0] if i + 1 < len(pareto) else ref_cost
                y = pareto[i][1]

                rect = patches.Rectangle(
                    (x1, 0), x2 - x1, y,
                    facecolor=to_rgba(color, 0.2),
                    edgecolor='none',
                    zorder=1
                )
                ax.add_patch(rect)

        # Compute hypervolume
        hv = compute_2d_hypervolume(points, ref_point)
        hypervolumes.append((name, hv, color))

        ax.set_xscale('log')
        ax.set_xlim(0.01, 10000)
        ax.set_ylim(0, 100)
        ax.set_xlabel('Cost per Task ($)')
        ax.set_ylabel('Score (%)')
        ax.set_title(f"{name}\nHypervolume = {hv:.0f}", fontsize=11, fontweight='bold')
        ax.grid(True, alpha=0.3)

        # Add reference point
        ax.axhline(y=ref_score, color='gray', linestyle=':', alpha=0.5)
        ax.axvline(x=ref_cost, color='gray', linestyle=':', alpha=0.5)

    # =========================================================================
    # Panel 5: Hypervolume bar chart (bottom right area)
    # =========================================================================
    ax_bar = fig.add_subplot(gs[0, 2])

    names = [h[0] for h in hypervolumes]
    values = [h[1] for h in hypervolumes]
    colors = [h[2] for h in hypervolumes]

    bars = ax_bar.bar(names, values, color=colors, edgecolor='white', linewidth=2)

    # Add value labels on bars
    for bar, val in zip(bars, values):
        ax_bar.text(bar.get_x() + bar.get_width()/2, bar.get_height() + 10,
                   f'{val:.0f}', ha='center', va='bottom', fontsize=11, fontweight='bold')

    ax_bar.set_ylabel('Hypervolume (log-cost × score)', fontsize=11)
    ax_bar.set_title('Cumulative Hypervolume by Period\n(Higher = Better Frontier)', fontsize=12, fontweight='bold')
    ax_bar.set_ylim(0, max(values) * 1.2)

    # Add growth annotations
    for i in range(1, len(values)):
        if values[i-1] > 0:
            growth = (values[i] - values[i-1]) / values[i-1] * 100
            if growth > 0:
                ax_bar.annotate(f'+{growth:.0f}%',
                               xy=(i, values[i]),
                               xytext=(i - 0.3, values[i] + 40),
                               fontsize=9, color='green',
                               arrowprops=dict(arrowstyle='->', color='green', lw=1))

    # =========================================================================
    # Panel 6: Frontier velocity chart
    # =========================================================================
    ax_vel = fig.add_subplot(gs[1, 2])

    brackets = [
        (40, 50, "40-50%"),
        (50, 60, "50-60%"),
        (70, 80, "70-80%"),
    ]

    velocity_data = []
    for low, high, label in brackets:
        bracket_results = [r for r in results if low <= r.score < high]
        if len(bracket_results) >= 2:
            bracket_results.sort(key=lambda r: r.date)
            first = bracket_results[0]
            cheapest = min(bracket_results, key=lambda r: r.cost_per_task)

            if first.cost_per_task > cheapest.cost_per_task:
                days = (cheapest.date - first.date).days
                if days > 0:
                    cost_reduction = first.cost_per_task / cheapest.cost_per_task
                    annualized = cost_reduction ** (365 / days)
                    velocity_data.append((label, cost_reduction, annualized, first.cost_per_task, cheapest.cost_per_task))

    if velocity_data:
        labels = [v[0] for v in velocity_data]
        reductions = [v[1] for v in velocity_data]

        # Use log scale for the bars since reductions vary wildly
        log_reductions = [np.log10(r) for r in reductions]

        bars = ax_vel.barh(labels, log_reductions, color=['#3B82F6', '#8B5CF6', '#EC4899'])

        # Add actual values as labels
        for i, (bar, red, data) in enumerate(zip(bars, reductions, velocity_data)):
            ax_vel.text(bar.get_width() + 0.1, bar.get_y() + bar.get_height()/2,
                       f'{red:,.0f}x\n(${data[3]:.0f}→${data[4]:.2f})',
                       va='center', fontsize=9)

        ax_vel.set_xlabel('Cost Reduction (log₁₀ scale)')
        ax_vel.set_title('Frontier Velocity by Score Bracket\n(How fast costs dropped at each performance level)', fontsize=11, fontweight='bold')
        ax_vel.set_xlim(0, max(log_reductions) * 1.5)

        # Add Moore's Law reference
        moores_law = np.log10(1.4)  # ~1.4x per year
        ax_vel.axvline(x=moores_law, color='gray', linestyle='--', alpha=0.7)
        ax_vel.text(moores_law + 0.05, 0.5, "Moore's Law\n(1.4x/yr)", fontsize=8, color='gray')

    plt.suptitle(f"Hypervolume Analysis: {dataset}\nMeasuring Pareto Frontier Evolution Over Time",
                fontsize=14, fontweight='bold', y=1.02)

    plt.tight_layout()

    if output_file:
        plt.savefig(output_file, dpi=150, bbox_inches='tight')
        print(f"Saved to {output_file}")
    else:
        plt.show()


def plot_animated_frontier(dataset: str = "v1_Semi_Private", output_file: str = None):
    """
    Create a single plot showing all frontiers overlaid with the hypervolume shaded.
    Shows both v1_Semi_Private (circles) and v1_Private_Eval (triangles).
    """
    # Get both Semi_Private and Private_Eval results
    results_semi = get_all_results("v1_Semi_Private")
    results_private = get_all_results("v1_Private_Eval")
    all_results = results_semi + results_private

    fig, ax = plt.subplots(figsize=(12, 8))

    periods = [
        ("< Mid 2024", date(2020, 1, 1), date(2024, 7, 1), "#F59E0B", 0.4),  # Yellow-orange
        ("Late 2024", date(2024, 7, 1), date(2025, 1, 1), "#EF4444", 0.5),   # Red
        ("2025", date(2025, 1, 1), date(2026, 1, 1), "#10B981", 0.7),        # Green
    ]

    ref_cost = 10000

    # Compute Pareto frontiers using all data combined
    # Draw in REVERSE order so older periods show through where frontiers overlap
    for name, start, end, color, alpha in reversed(periods):
        cumulative = [r for r in all_results if r.date < end]
        if not cumulative:
            continue

        points = [(r.cost_per_task, r.score) for r in cumulative]
        pareto = get_pareto_front(points)

        if pareto:
            # Draw frontier line
            pareto_x = [p[0] for p in pareto] + [ref_cost]
            pareto_y = [p[1] for p in pareto] + [pareto[-1][1]]
            ax.step(pareto_x, pareto_y, where='post', color=color, linewidth=3,
                   label=f'{name}', alpha=0.9)

            # Fill area
            fill_x = [0.01] + pareto_x
            fill_y = [pareto[0][1]] + pareto_y
            ax.fill_between(fill_x, fill_y, step='post', color=color, alpha=alpha * 0.4)

    # Plot all points colored by their period
    def get_period_color(result_date):
        for name, start, end, color, alpha in periods:
            if start <= result_date < end:
                return color
        return "#9CA3AF"  # Default gray for anything outside defined periods

    # Plot Semi_Private as circles
    for r in results_semi:
        color = get_period_color(r.date)
        ax.scatter(r.cost_per_task, r.score, c=color, s=50, alpha=0.8, zorder=5,
                   edgecolors='white', linewidth=0.5, marker='o')

    # Plot Private_Eval as squares
    for r in results_private:
        color = get_period_color(r.date)
        ax.scatter(r.cost_per_task, r.score, c=color, s=60, alpha=0.8, zorder=5,
                   edgecolors='white', linewidth=0.5, marker='s')

    # Label key points with clean short names
    label_map = {
        # Historical (Private_Eval)
        "Icecuber (Kaggle 2020)": "Icecuber",
        "2020 Ensemble (all teams)": "2020 Ensemble",
        "2021 Record": "2021 Record",
        "Michael Hodel (post-ARCathon)": "Hodel",
        "MindsAI 2023 (end of year)": "MindsAI '23",
        "ARChitects (Kaggle 1st)": "ARChitects",
        "MindsAI 2024": "MindsAI '24",
        # Semi_Private
        "Ryan Greenblatt": "Greenblatt",
        "o3-preview (high compute)": "o3 high",
        "o3-preview (low compute)": "o3 low",
        "Jeremy Berman (Sept 2025)": "Berman Sep '25",
        "Jeremy Berman (Dec 2024)": "Berman Dec '24",
        "jeremy_sept_2025": "Berman Sep '25",
        "gpt-5-2-2025-12-11-thinking-xhigh": "GPT-5.2 xhigh",
        "gpt-5-2-2025-12-11-thinking-high": "GPT-5.2 high",
        "grok-4-fast-reasoning": "Grok-4 fast",
        "gemini-3-deep-think-preview": "Gemini-3 deep",
        "opus-4-5-thinking-64k": "Opus 4.5 64k",
        "ARChitects": "ARChitects",
        "Akyürek et al. (MIT TTT)": "MIT TTT",
    }
    key_names = set(label_map.keys())

    for r in all_results:
        if r.name in key_names:
            label = label_map[r.name]
            ax.annotate(label, (r.cost_per_task, r.score),
                       fontsize=8, xytext=(5, 5), textcoords='offset points')

    ax.set_xscale('log')
    ax.set_xlim(0.01, 10000)
    ax.set_ylim(0, 105)
    ax.set_xlabel('Cost per Task ($)', fontsize=12)
    ax.set_ylabel('Score (%)', fontsize=12)
    ax.set_title('Pareto Frontier Evolution: The Expanding Hypervolume\n'
                '(Shaded area = hypervolume dominated by frontier at each period)',
                fontsize=13, fontweight='bold')

    # Add marker legend
    from matplotlib.lines import Line2D
    legend_elements = [
        Line2D([0], [0], marker='o', color='w', markerfacecolor='gray', markersize=8, label='Semi-Private'),
        Line2D([0], [0], marker='s', color='w', markerfacecolor='gray', markersize=8, label='Private (Kaggle)'),
    ]
    leg1 = ax.legend(handles=legend_elements, loc='upper left', fontsize=9, title='Dataset')
    ax.add_artist(leg1)
    ax.legend(loc='lower right', fontsize=10, title='Period')
    ax.grid(True, alpha=0.3)

    # Add arrow showing direction of progress
    ax.annotate('', xy=(0.03, 80), xytext=(1, 40),
               arrowprops=dict(arrowstyle='->', color='black', lw=2))
    ax.text(0.08, 55, 'Progress\n(↑Score, ↓Cost)', fontsize=10, ha='center')

    plt.tight_layout()

    if output_file:
        plt.savefig(output_file, dpi=150, bbox_inches='tight')
        print(f"Saved to {output_file}")
    else:
        plt.show()


if __name__ == "__main__":
    analyze_hypervolume_evolution("v1_Semi_Private")
    compute_frontier_velocity()
    plot_hypervolume_visualization("v1_Semi_Private", "hypervolume_analysis.png")
    plot_animated_frontier("v1_Semi_Private", "frontier_evolution.png")
