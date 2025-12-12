# The ARC-AGI Leaderboard Is Misleading: A Hypervolume Analysis of Real Progress

*December 2025*

The [ARC Prize leaderboard](https://arcprize.org/leaderboard) shows a striking pattern: a near-perfect 45-degree correlation between cost and score. Spend more, get better results. This seems to suggest we're just buying performance with compute rather than finding smarter solutions.

But this interpretation is wrong. The leaderboard is fundamentally misleading because it shows **snapshot costs** from when results were achieved, not dynamically updated prices. And worse—the historical high-cost entries that would show dramatic efficiency improvements have been quietly removed from the official data.

When you compile the full historical record and apply proper economic analysis, a different story emerges: **we're making algorithmic progress at a rate that dwarfs Moore's Law**.

![Full historical analysis of ARC-AGI showing score vs cost, score over time, cost over time, and efficiency over time](images/full_history_v1_Semi_Private.png)
*Figure 1: The full picture. Top-left shows the 45° correlation everyone notices. But the bottom panels reveal the real story: dramatic cost spikes (Greenblatt at $400, o3 at $4,560) followed by rapid efficiency gains. Red dots are historical results missing from the official leaderboard; blue dots are current official data.*

## The Problem with Snapshot Costs

The ARC-AGI leaderboard displays cost-per-task as a static number from when each result was submitted. When Ryan Greenblatt achieved 43% accuracy in June 2024, his approach cost approximately **$400 per task** using GPT-4o to generate and debug thousands of Python programs.

Six months later, the MIT Test-Time Training approach achieved **47.5% accuracy at $5 per task**—an 80x cost reduction for similar performance.

But the leaderboard doesn't show this. If you look at the official JSON data from `arcprize.org/media/data/leaderboard/evaluations.json`, Greenblatt's entry isn't even there anymore. The leaderboard has been effectively "refreshed" to show only recent results.

This creates a survivorship bias that obscures the true trajectory of progress.

## Reconstructing the Full History

By compiling data from the [ARC Prize 2024 Technical Report](https://arxiv.org/html/2412.04604v2), blog posts, and GitHub repositories, we can reconstruct the historical record:

| Date | Method | Score | Cost/Task | Model |
|------|--------|-------|-----------|-------|
| Nov 2020 | Icecuber | 20% | $0.20 | Brute-force DSL |
| Nov 2023 | MindsAI | 33% | $0.50 | Custom |
| Jun 2024 | Ryan Greenblatt | 43% | $400.00 | GPT-4o |
| Sep 2024 | o1-preview | 18% | $0.50 | o1-preview |
| Nov 2024 | ARChitects | 53.5% | $0.20 | TTT approach |
| Dec 2024 | Jeremy Berman | 53.6% | $29.00 | Claude 3.5 Sonnet |
| Dec 2024 | MIT TTT | 47.5% | $5.00 | 8B custom |
| Dec 2024 | o3-preview (low) | 75.7% | $200.00 | o3-preview |
| Dec 2024 | o3-preview (high) | 87.5% | $4,560.00 | o3-preview |
| Jun 2025 | Product-of-Experts | 71.6% | $0.02 | Unknown |
| Sep 2025 | Jeremy Berman | 79.6% | $8.42 | Unknown |

## Measuring Progress: The Hypervolume Indicator

To properly measure how the efficiency frontier has evolved, we need a metric from multi-objective optimization: the **hypervolume indicator**.

The hypervolume measures the "volume" of objective space dominated by a Pareto front. In our case, we want to maximize score while minimizing cost. A larger hypervolume means a better frontier—more performance available at each cost level.

Computing the cumulative hypervolume at each time period:

| Period | Hypervolume | Change |
|--------|-------------|--------|
| 2020-2023 | 150 | — |
| Early 2024 | 172 | +15% |
| Late 2024 | 307 | +78% |
| 2025 | 435 | +42% |

The hypervolume nearly **tripled** from 2020-2023 to 2025. This isn't incremental progress—it's a fundamental shift in what's achievable.

![Hypervolume analysis showing Pareto frontier evolution across four time periods, cumulative hypervolume growth, and frontier velocity comparison](images/hypervolume_analysis.png)
*Figure 2: Quantifying the frontier shift. The four left panels show the Pareto frontier (and shaded hypervolume) at each time period. Top-right: cumulative hypervolume growth (+78% in late 2024, +42% in 2025). Bottom-right: frontier velocity by score bracket—the 70-80% bracket shows 10,000x cost reduction, dwarfing Moore's Law (gray dashed line).*

## Frontier Velocity: Faster Than Moore's Law

The most striking finding is the **frontier velocity**—how fast costs drop at fixed performance levels:

| Score Bracket | First Achievement | Best Today | Cost Reduction | Timeframe |
|---------------|-------------------|------------|----------------|-----------|
| 40-50% | $400 (Greenblatt) | $5 (MIT TTT) | **80x** | 6 months |
| 70-80% | $200 (o3 low) | $0.02 (PoE) | **10,000x** | 5 months |
| 75-80% | $200 (o3 low) | $8.42 (Berman) | **24x** | 9 months |

For comparison, Moore's Law predicts approximately **1.4x cost reduction per year** for compute. The ARC-AGI frontier is moving at **80-10,000x per year** depending on the performance bracket.

This isn't hardware improvement. This is **algorithmic progress**—discovering fundamentally more efficient approaches to the problem.

![Pareto frontier evolution showing expanding hypervolume from 2020-2023 through 2025](images/frontier_evolution.png)
*Figure 3: The expanding hypervolume. Each colored region shows the cumulative Pareto frontier at that time period. Gray (2020-2023) is barely visible in the bottom-left. Orange (Early 2024) extends to Greenblatt's $400 result. Red (Late 2024) adds o3's high scores at extreme cost. Green (2025) dominates everything—Product-of-Experts achieves 72% at just $0.02/task. The arrow shows the direction of progress: up and left.*

## What's Driving the Progress?

Three key innovations have driven the efficiency frontier leftward:

### 1. Test-Time Training (TTT)
The MIT/Cornell approach trains on 400,000 synthetically-generated ARC tasks, achieving 6x improvement over base fine-tuned models. This represents a shift from "throw more inference compute at it" to "train a specialized model."

### 2. Evolutionary Test-Time Compute
Jeremy Berman's approach uses genetic algorithms to evolve Python transform functions, selecting the "fittest" candidates across generations. This achieves 79.6% at $8.42/task—25x more efficient than o3.

### 3. Product-of-Experts
This approach achieves 71.6% at just $0.02/task—a 10,000x improvement over o3's low-compute configuration for similar performance. The details aren't fully public, but it represents a fundamental breakthrough in efficiency.

## The Real Story

The 45-degree correlation on the leaderboard is real, but it's **temporary**. Each expensive breakthrough gets rapidly optimized:

1. **Greenblatt** proves LLM-guided program synthesis can crack ARC at $400/task
2. **MIT TTT** achieves similar results at $5/task using specialized training
3. **o3** pushes the ceiling to 87.5% at $4,560/task
4. **Berman** matches o3's practical performance at $8.42/task

The pattern is: **expensive proof-of-concept → rapid algorithmic optimization → efficiency frontier shifts left**.

## Implications

### For the ARC Prize
The leaderboard should show adjusted costs, or at minimum, include historical entries. The current presentation obscures the remarkable progress being made.

### For AI Progress
We're not just scaling our way to AGI. The 10,000x efficiency improvements demonstrate that **algorithmic innovation still matters**—perhaps more than raw compute.

### For Practitioners
Today's expensive frontier model will be tomorrow's commodity. The cost-performance Pareto frontier is moving leftward faster than any hardware roadmap. Plan accordingly.

## Methodology

All analysis code is available in this repository:

- `historical_arc_results.py` - Manually compiled historical data
- `historical_pricing.py` - LLM API pricing timeline
- `compute_hypervolume.py` - Hypervolume calculation and visualization
- `plot_full_history.py` - Combined analysis with official + historical data

Data sources:
- [ARC Prize 2024 Technical Report](https://arxiv.org/html/2412.04604v2)
- [OpenAI o3 Breakthrough Announcement](https://arcprize.org/blog/oai-o3-pub-breakthrough)
- [2024 Progress on ARC-AGI-Pub](https://arcprize.org/blog/2024-progress-arc-agi-pub)
- [Jeremy Berman's Substack](https://jeremyberman.substack.com/)
- [LLM Price Reduction Timeline](https://reasoningengine.ai/p/llms-price-reduction-timeline)
- [Epoch AI: LLM Inference Price Trends](https://epoch.ai/data-insights/llm-inference-price-trends)

---

*The hypervolume is expanding. The frontier is shifting. We're making real progress—the leaderboard just isn't showing it.*
