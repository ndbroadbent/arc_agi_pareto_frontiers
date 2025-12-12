#!/usr/bin/env python3
"""
ARC-AGI Leaderboard Scatter Plot with Adjusted Costs

The official leaderboard shows SNAPSHOT costs from when results were achieved.
This script creates visualizations comparing:
1. Original reported costs (snapshot)
2. Adjusted costs based on current API pricing

Key insight: Older entries appear more expensive than they would be today
because API costs have dropped significantly over time.
"""

import json
from pathlib import Path
from datetime import datetime

import matplotlib.pyplot as plt
import numpy as np

DATA_DIR = Path(__file__).parent

# Current API pricing (as of Dec 2025) - per 1M tokens
# Source: https://github.com/arcprize/arc-agi-benchmarking/blob/main/src/arc_agi_benchmarking/models.yml
CURRENT_PRICING = {
    # Anthropic
    "claude-3-opus": {"input": 15.0, "output": 75.0},
    "claude-3-5-sonnet": {"input": 3.0, "output": 15.0},
    "claude-3-7-sonnet": {"input": 3.0, "output": 15.0},
    "claude-3-haiku": {"input": 0.8, "output": 4.0},
    "claude-4-opus": {"input": 15.0, "output": 75.0},
    "claude-4-5-opus": {"input": 15.0, "output": 75.0},
    # OpenAI
    "gpt-4o": {"input": 2.5, "output": 10.0},
    "gpt-4o-mini": {"input": 0.15, "output": 0.6},
    "gpt-4-turbo": {"input": 10.0, "output": 30.0},
    "o1": {"input": 15.0, "output": 60.0},
    "o1-mini": {"input": 1.1, "output": 4.4},
    "o3-mini": {"input": 1.1, "output": 4.4},
    # Google
    "gemini-1.5-pro": {"input": 1.25, "output": 5.0},
    "gemini-2.0-flash": {"input": 0.1, "output": 0.4},
    # DeepSeek
    "deepseek-r1": {"input": 0.55, "output": 2.19},
}

# Historical pricing multipliers (estimate how much more expensive APIs were)
# Based on known price drops over time
HISTORICAL_PRICE_MULTIPLIERS = {
    # Date ranges and their estimated multiplier vs current prices
    "2024-01": 3.0,  # Early 2024 - APIs were ~3x more expensive
    "2024-06": 2.0,  # Mid 2024 - ~2x more expensive
    "2024-09": 1.5,  # Late 2024 - ~1.5x more expensive
    "2025-01": 1.2,  # Early 2025 - ~1.2x more expensive
    "2025-06": 1.0,  # Current - baseline
}


def get_price_multiplier(date_str: str | None) -> float:
    """Estimate how much more expensive the API was at the given date"""
    if not date_str:
        return 1.0

    date = date_str[:7]  # YYYY-MM

    # Find the closest historical period
    for period, multiplier in sorted(HISTORICAL_PRICE_MULTIPLIERS.items(), reverse=True):
        if date >= period:
            return multiplier

    return 3.0  # Default for very old entries


def load_data():
    """Load evaluations and models data"""
    with open(DATA_DIR / "evaluations.json") as f:
        evaluations = json.load(f)
    with open(DATA_DIR / "models.json") as f:
        models = json.load(f)
    return evaluations, models


def create_scatter_plot(
    dataset_id: str = "v1_Semi_Private",
    show_adjusted: bool = True,
    output_file: str | None = None,
):
    """
    Create scatter plot of Score vs Cost per Task

    Args:
        dataset_id: Which dataset to plot (v1_Semi_Private, v2_Semi_Private, etc.)
        show_adjusted: Whether to show adjusted costs alongside original
        output_file: If provided, save to this file instead of showing
    """
    evaluations, models = load_data()

    # Create model lookup
    model_lookup = {m["id"]: m for m in models}

    # Filter to dataset and displayable entries
    ds_evals = [
        e for e in evaluations
        if e["datasetId"] == dataset_id
        and e.get("display", True)
        and e["costPerTask"] > 0
        and e["score"] > 0
    ]

    # Prepare data
    data = []
    for e in ds_evals:
        model = model_lookup.get(e["modelId"], {})
        date = model.get("modelReleaseDate")
        provider = model.get("providerId", "Other")
        multiplier = get_price_multiplier(date)

        data.append({
            "model": e["modelId"],
            "score": e["score"] * 100,  # Convert to percentage
            "original_cost": e["costPerTask"],
            "adjusted_cost": e["costPerTask"] / multiplier,
            "provider": provider,
            "date": date,
            "multiplier": multiplier,
        })

    # Color mapping by provider
    provider_colors = {
        "Anthropic": "#D97706",  # Orange
        "OpenAI": "#10B981",     # Green
        "Google": "#3B82F6",     # Blue
        "xAI": "#8B5CF6",        # Purple
        "Meta": "#06B6D4",       # Cyan
        "Deepseek": "#EC4899",   # Pink
        "Human": "#6B7280",      # Gray
        "ARC Prize 2024": "#EF4444",  # Red
        "ARC Prize 2025": "#F59E0B",  # Amber
    }

    # Create figure
    if show_adjusted:
        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(16, 7))
    else:
        fig, ax1 = plt.subplots(1, 1, figsize=(10, 7))

    # Plot original costs
    for d in data:
        color = provider_colors.get(d["provider"], "#9CA3AF")
        ax1.scatter(
            d["original_cost"],
            d["score"],
            c=color,
            s=80,
            alpha=0.7,
            edgecolors="white",
            linewidth=0.5,
        )
        # Label notable points
        if d["score"] > 50 or d["original_cost"] > 10:
            ax1.annotate(
                d["model"][:20],
                (d["original_cost"], d["score"]),
                fontsize=7,
                alpha=0.8,
                xytext=(5, 5),
                textcoords="offset points",
            )

    ax1.set_xscale("log")
    ax1.set_xlabel("Cost per Task ($) - SNAPSHOT (as reported)", fontsize=11)
    ax1.set_ylabel("Score (%)", fontsize=11)
    ax1.set_title(f"ARC-AGI Leaderboard: {dataset_id}\n(Original Reported Costs)", fontsize=12)
    ax1.grid(True, alpha=0.3)
    ax1.set_xlim(0.01, 500)
    ax1.set_ylim(0, 105)

    if show_adjusted:
        # Plot adjusted costs
        for d in data:
            color = provider_colors.get(d["provider"], "#9CA3AF")
            ax2.scatter(
                d["adjusted_cost"],
                d["score"],
                c=color,
                s=80,
                alpha=0.7,
                edgecolors="white",
                linewidth=0.5,
            )
            # Label notable points
            if d["score"] > 50 or d["adjusted_cost"] > 5:
                ax2.annotate(
                    d["model"][:20],
                    (d["adjusted_cost"], d["score"]),
                    fontsize=7,
                    alpha=0.8,
                    xytext=(5, 5),
                    textcoords="offset points",
                )

        ax2.set_xscale("log")
        ax2.set_xlabel("Cost per Task ($) - ADJUSTED (current API prices)", fontsize=11)
        ax2.set_ylabel("Score (%)", fontsize=11)
        ax2.set_title(f"ARC-AGI Leaderboard: {dataset_id}\n(Adjusted for Current API Pricing)", fontsize=12)
        ax2.grid(True, alpha=0.3)
        ax2.set_xlim(0.01, 500)
        ax2.set_ylim(0, 105)

    # Create legend
    legend_elements = [
        plt.scatter([], [], c=color, s=80, label=provider, alpha=0.7)
        for provider, color in provider_colors.items()
        if any(d["provider"] == provider for d in data)
    ]
    ax1.legend(handles=legend_elements, loc="upper left", fontsize=9)

    plt.tight_layout()

    if output_file:
        plt.savefig(output_file, dpi=150, bbox_inches="tight")
        print(f"Saved to {output_file}")
    else:
        plt.show()

    return data


def create_comparison_table(dataset_id: str = "v1_Semi_Private"):
    """Print table comparing original vs adjusted costs"""
    evaluations, models = load_data()
    model_lookup = {m["id"]: m for m in models}

    ds_evals = [
        e for e in evaluations
        if e["datasetId"] == dataset_id
        and e.get("display", True)
        and e["costPerTask"] > 0
    ]
    ds_evals.sort(key=lambda x: -x["score"])

    print(f"\n{'=' * 100}")
    print(f"COST COMPARISON: {dataset_id}")
    print(f"{'=' * 100}")
    print(f"{'Model':<35} {'Score':>7} {'Original':>12} {'Adjusted':>12} {'Multiplier':>10} {'Date':<12}")
    print("-" * 100)

    for e in ds_evals[:30]:
        model = model_lookup.get(e["modelId"], {})
        date_raw = model.get("modelReleaseDate")
        date = date_raw[:10] if date_raw else "N/A"
        multiplier = get_price_multiplier(date_raw)
        adjusted = e["costPerTask"] / multiplier

        print(
            f"{e['modelId']:<35} "
            f"{e['score']*100:>6.1f}% "
            f"${e['costPerTask']:>10.2f} "
            f"${adjusted:>10.2f} "
            f"{multiplier:>9.1f}x "
            f"{date:<12}"
        )


if __name__ == "__main__":
    import sys

    dataset = sys.argv[1] if len(sys.argv) > 1 else "v1_Semi_Private"
    output = sys.argv[2] if len(sys.argv) > 2 else None

    print(f"Creating scatter plot for {dataset}...")
    create_scatter_plot(dataset, show_adjusted=True, output_file=output)

    print("\n")
    create_comparison_table(dataset)
