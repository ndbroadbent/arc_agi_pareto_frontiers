#!/usr/bin/env python3
"""
ARC-AGI Leaderboard Analysis

The ARC Prize leaderboard shows cost-per-task as a SNAPSHOT from when results were achieved,
NOT dynamically updated as API costs decrease over time. This script analyzes the data
and creates adjusted visualizations.

Data sources:
- https://arcprize.org/media/data/leaderboard/evaluations.json
- https://arcprize.org/media/data/leaderboard/models.json
"""

import json
import subprocess
from pathlib import Path
from datetime import datetime

DATA_DIR = Path(__file__).parent


def download_data():
    """Download the latest leaderboard data from arcprize.org"""
    urls = {
        "evaluations.json": "https://arcprize.org/media/data/leaderboard/evaluations.json",
        "models.json": "https://arcprize.org/media/data/leaderboard/models.json",
    }
    for filename, url in urls.items():
        filepath = DATA_DIR / filename
        print(f"Downloading {filename}...")
        subprocess.run(["curl", "-s", url, "-o", str(filepath)], check=True)
        print(f"  Saved to {filepath}")


def load_data():
    """Load evaluations and models data"""
    with open(DATA_DIR / "evaluations.json") as f:
        evaluations = json.load(f)
    with open(DATA_DIR / "models.json") as f:
        models = json.load(f)
    return evaluations, models


def explore_data():
    """Print summary statistics about the leaderboard data"""
    evaluations, models = load_data()

    print("=" * 60)
    print("ARC-AGI LEADERBOARD DATA SUMMARY")
    print("=" * 60)

    print(f"\nTotal evaluation entries: {len(evaluations)}")
    print(f"Total unique models: {len(models)}")

    datasets = set(e["datasetId"] for e in evaluations)
    print(f"\nDatasets: {datasets}")

    # Count entries per dataset
    print("\nEntries per dataset:")
    for ds in sorted(datasets):
        count = sum(1 for e in evaluations if e["datasetId"] == ds)
        print(f"  {ds}: {count}")

    # Models by provider
    providers = {}
    for m in models:
        provider = m.get("providerId", "Unknown")
        providers[provider] = providers.get(provider, 0) + 1

    print("\nModels by provider:")
    for provider, count in sorted(providers.items(), key=lambda x: -x[1]):
        print(f"  {provider}: {count}")

    # Cost range
    costs = [e["costPerTask"] for e in evaluations if e["costPerTask"] > 0]
    print(f"\nCost per task range: ${min(costs):.4f} - ${max(costs):.2f}")

    # Top scores by dataset
    print("\n" + "=" * 60)
    print("TOP SCORES BY DATASET")
    print("=" * 60)

    for ds in sorted(datasets):
        print(f"\n{ds}:")
        ds_evals = [e for e in evaluations if e["datasetId"] == ds]
        ds_evals.sort(key=lambda x: -x["score"])
        for e in ds_evals[:5]:
            print(f"  {e['modelId']:40} | {e['score']*100:5.1f}% | ${e['costPerTask']:.2f}/task")


def print_full_leaderboard(dataset_id: str = "v1_Semi_Private"):
    """Print full leaderboard for a specific dataset"""
    evaluations, models = load_data()

    # Create model lookup
    model_lookup = {m["id"]: m for m in models}

    # Filter and sort
    ds_evals = [e for e in evaluations if e["datasetId"] == dataset_id]
    ds_evals.sort(key=lambda x: -x["score"])

    print(f"\n{'=' * 80}")
    print(f"FULL LEADERBOARD: {dataset_id}")
    print(f"{'=' * 80}")
    print(f"{'Model':<45} {'Score':>8} {'Cost/Task':>12} {'Provider':<15} {'Date':<12}")
    print("-" * 95)

    for e in ds_evals:
        model = model_lookup.get(e["modelId"], {})
        provider = model.get("providerId", "")
        date = model.get("modelReleaseDate", "")
        if date:
            date = date[:10]
        print(f"{e['modelId']:<45} {e['score']*100:>7.1f}% ${e['costPerTask']:>10.2f} {provider:<15} {date:<12}")


if __name__ == "__main__":
    import sys

    if len(sys.argv) > 1 and sys.argv[1] == "download":
        download_data()
    elif len(sys.argv) > 1 and sys.argv[1] == "leaderboard":
        dataset = sys.argv[2] if len(sys.argv) > 2 else "v1_Semi_Private"
        print_full_leaderboard(dataset)
    else:
        explore_data()
