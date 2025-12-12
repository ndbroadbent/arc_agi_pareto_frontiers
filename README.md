# ARC-AGI Leaderboard Analysis

An analysis of the [ARC Prize](https://arcprize.org/) leaderboard revealing that the official cost-per-task metrics are misleading snapshots that obscure dramatic algorithmic progress.

## Key Finding

The ARC-AGI leaderboard shows a 45° correlation between cost and score, suggesting we're just "buying" performance with compute. But when you compile the full historical record (including entries removed from the official data), a different story emerges:

- **40-50% accuracy**: $400 → $5 (**80x** cost reduction in 6 months)
- **70-80% accuracy**: $200 → $0.02 (**10,000x** cost reduction in 5 months)

This frontier velocity far exceeds Moore's Law (~1.4x/year) and represents genuine algorithmic progress.

## Blog Post

See [`arc_agi_leaderboard_analysis.md`](arc_agi_leaderboard_analysis.md) for the full analysis.

## Project Structure

```
├── arc_agi_leaderboard_analysis.md  # Main blog post
├── data/
│   ├── evaluations.json             # Official leaderboard data
│   ├── models.json                  # Model metadata
│   └── poetiq_arc2.json             # Additional ARC-AGI-2 data
├── images/
│   ├── full_history_v1_Semi_Private.png
│   ├── hypervolume_analysis.png
│   ├── frontier_evolution.png
│   └── ...                          # Additional visualizations
├── historical_arc_results.py        # Manually compiled historical data
├── historical_pricing.py            # LLM API pricing timeline (2022-2025)
├── compute_hypervolume.py           # Hypervolume indicator calculation
├── plot_full_history.py             # Combined historical analysis
├── analyze_leaderboard.py           # Basic leaderboard exploration
├── adjusted_leaderboard.py          # Cost adjustment analysis
└── analyze_efficiency.py            # Efficiency trend analysis
```

## Usage

### Setup

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install matplotlib numpy scipy
```

### Download Latest Data

```bash
python3 analyze_leaderboard.py download
```

### Generate Visualizations

```bash
# Full historical analysis
python3 plot_full_history.py v1_Semi_Private

# Hypervolume analysis
python3 compute_hypervolume.py

# Basic leaderboard exploration
python3 analyze_leaderboard.py
```

### View Historical Results

```bash
python3 historical_arc_results.py
```

## Data Sources

- [ARC Prize Leaderboard](https://arcprize.org/leaderboard) - Official data
- [ARC Prize 2024 Technical Report](https://arxiv.org/html/2412.04604v2) - Historical results
- [OpenAI o3 Announcement](https://arcprize.org/blog/oai-o3-pub-breakthrough) - o3 costs
- [Jeremy Berman's Substack](https://jeremyberman.substack.com/) - Evolutionary approach
- [Epoch AI](https://epoch.ai/data-insights/llm-inference-price-trends) - LLM price trends
- [LLM Price Timeline](https://reasoningengine.ai/p/llms-price-reduction-timeline) - Historical pricing

## Key Concepts

### Hypervolume Indicator
A metric from multi-objective optimization measuring the "volume" of objective space dominated by a Pareto front. Larger hypervolume = better frontier (more performance available at each cost level).

### Frontier Velocity
The rate at which the Pareto frontier shifts leftward (cost reduction) at fixed performance levels. Measured as cost reduction factor per time period.

### Technical Change vs Efficiency Change
- **Technical Change (TC)**: The frontier itself shifts outward (new algorithms discovered)
- **Efficiency Change (EC)**: Points move toward the existing frontier (better implementation)

Our analysis shows strong Technical Change—we're discovering fundamentally more efficient approaches, not just optimizing existing ones.

## License

MIT
