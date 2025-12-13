great. but.... the article is now super boring and not fun to read at all. very dry. not publishable. also the graphs got destroyed and the entire point is lost. there's just way too many annoying 'caveats' and nonsense like that. at some point you just have to state a point and not shower the reader in caveats and disclaimers. what we've also done is fetched way more data and made this post way more comprehensive, and updated the graphs as well. can you improve this now?

------

### What to change (so it’s fun *and* still defensible)

1. **Kill the “Definitions and Caveats” wall.** Replace with a 3-line “Small print” callout. Put the rest in an appendix nobody has to read.

2. **Lead with the two punchlines as a mini-story**, not a meta-critique of the leaderboard:

   * 75-80%: ~$200/task → ~$0.34/task (≈580x) in ~1 year
   * 40-50%: ~$400/task → ~$0.03/task (≈13,000x) in ~17 months
     Then explain why the leaderboard makes this hard to see.

3. **Make the diagonal line the villain, not the reader.**
   “The chart is a photograph. Progress is a movie.”

4. **Use fewer milestones in the main body.** Keep the big tables, but move them to an appendix or collapsible section. In the main narrative, keep 6-8 “named” points max.

5. **Fix the plot labeling bug in Figure 2’s 50-60% bracket.**
   The “2x (0→0.12)” label looks like a mistake (cost can’t be 0). This single “0” will make people doubt the whole analysis. Show 2 significant digits for both endpoints.

6. **Make Figure 3 match your framing.**
   It currently shows both Semi-Private circles and Private (Kaggle) squares. That’s fine, but the caption and surrounding text should say: “Frontier and hypervolume are computed on Semi-Private; Kaggle squares are context.”

7. **Make one simple distinction about “cost”:** run cost, not training. One sentence. Done.

8. **Do not apologize for caveats.** Put them in a footnote tone: “If you want to argue about benchmark splits, here’s the exact split.”

---

## A rewritten version that keeps your edge (and keeps the point)

# The ARC-AGI Leaderboard Is Easy to Misread: What the Cost Numbers Actually Show

*December 2025*

Open the ARC Prize leaderboard and you’ll see an eerie pattern: higher score, higher cost. It’s easy to walk away with the wrong lesson:

> “ARC progress is just compute. Pay more, get more.”

That’s not what’s happening.

The leaderboard is a **snapshot**. Each dot uses the **price and setup from the moment the result was run**, not what that method would cost after a year of cheaper models, better scaffolding, and distilled pipelines.

If you turn the snapshot into a time series, the story flips: **the efficiency frontier has been sprinting left**.

### The two numbers that matter

On the **v1_Semi_Private** evaluation set:

* **70-80% accuracy** went from **~$200/task (o3, Dec 2024)** to **~$0.34/task (best 2025 entry)**. That’s **~580x cheaper** in about a year.
* **40-50% accuracy** went from **~$400/task (Greenblatt, Jun 2024)** to **~$0.03/task (Grok-4 fast, 2025)**. That’s **~13,000x cheaper** in about 17 months.

That is not “hardware got 1.4x better.” That is the frontier moving.

---

## What to take away

* **The leaderboard is a photograph, not a movie.** The diagonal trend mostly reflects “what frontier runs looked like at the time,” not what’s achievable now.
* **Some expensive historical runs won’t show up** because of constraints like the **$10k total cost cap** and evolving verification rules.
* **The real action is the frontier shifting left.** Expensive breakthroughs get rapidly compressed into cheap, repeatable systems.

---

![Full historical analysis of ARC-AGI showing score vs cost, score over time, cost over time, and efficiency over time](images/full_history_v1_Semi_Private.png)
*Figure 1: Semi-private (v1_Semi_Private) history. The top-left scatter shows a moderate correlation between log-cost and score (R²≈0.57). The bottom panels reveal the real story: brief “expensive spikes” followed by rapid cost collapse.*

---

## Small print (so we don’t fight about the wrong thing)

* This post’s core cost-frontier analysis uses **v1_Semi_Private (100 tasks)** because it has the most consistent cost data across many 2025 entries.
* **Cost per task = run cost** (API tokens or GPU inference), not training or R&D time.

If you want the full benchmark taxonomy and cost-estimation assumptions, it’s in the appendix.

---

## Why the leaderboard “cost vs score” plot creates a diagonal illusion

Here’s the mechanism that produces the misleading vibe:

1. **Frontier results are usually expensive at birth.**
   New ideas get tried with frontier models, lots of sampling, and messy scaffolds.

2. **Then the idea gets industrialized.**
   People distill, cache, prune, fine-tune, batch, and port it to cheaper models.

3. **The leaderboard preserves the birth certificate.**
   It shows the original cost, not the later “mature” cost.

So the diagonal isn’t proof that performance is permanently expensive. It’s proof that **the first version of a breakthrough is usually inefficient**.

---

## The movie version: the Pareto frontier over time

To measure progress properly you want the frontier, not the cloud of points.

I use the **hypervolume** of the Pareto frontier (maximize score, minimize cost), computed in log10(cost) so that a 10x cost drop matters equally anywhere on the chart.

The headline result:

* **Hypervolume grew from ~80 (2020-2023) to ~489 (2025)** on v1_Semi_Private, a **~6x expansion** of the dominated region.

That’s not “a few points got better.” That’s the entire feasible cost-performance menu expanding.

![Hypervolume analysis showing Pareto frontier evolution across four time periods, cumulative hypervolume growth, and frontier velocity comparison](images/hypervolume_analysis.png)
*Figure 2: v1_Semi_Private frontier progression. The late-2024 jump is the big step-change; 2025 adds a huge amount of density and pushes the frontier left with many low-cost entries.*

### One fix you should make to Figure 2

In the “Frontier Velocity” panel, the **50-60% bar shows “0→0.12”** (cost can’t be 0). That looks like a rounding/formatting bug. Show at least 2 significant digits for endpoints.

---

## Frontier velocity: the part that should make you sit up

If you only remember one chart from this post, make it this:

* **40-50% bracket:** ~$400 → ~$0.03 (≈13,000x)
* **70-80% bracket:** ~$200 → ~$0.34 (≈580x)

These are not subtle improvements. This is the same pattern twice:

> expensive proof-of-concept → ruthless optimization → cheap, repeatable performance

![Pareto frontier evolution showing expanding hypervolume from 2020-2023 through 2025](images/frontier_evolution.png)
*Figure 3: Frontier evolution. Green is 2025. Red is late 2024. Orange is pre-mid-2024. Circles are Semi-Private entries (used for the main frontier metrics). Squares are Kaggle Private milestones shown for context.*

### One fix you should make to Figure 3

It’s getting crowded. To keep it punchy:

* Fade all non-frontier points more aggressively.
* Keep labels only for 6-8 anchor points (Greenblatt, o3 low/high, Grok-4 fast, the best 2025 70-80% entry, Berman Sep ’25, ARChitects).
* Make the period boundaries match Figure 2 exactly (2020-2023, early 2024, late 2024, 2025).

---

## What’s driving the leftward shift?

Three forces keep repeating:

### 1) Train the instinct (TTT-style approaches)

Instead of spending inference compute “thinking harder,” you pre-train the model’s instincts on ARC-like distributions. Inference gets cheaper, training cost gets amortized.

### 2) Search better (evolutionary / scaffolding-heavy test-time compute)

Berman-style pipelines evolve candidates across generations, using models to generate and judge. Early versions look like program search; later versions look like language-program search. Either way, you’re buying efficiency by being smarter about where compute goes.

### 3) Cheaper base models + distillation

Even if the algorithm stayed the same, the price-performance of the underlying model moves. But the frontier shifts you’re measuring are so large that “pricing alone” can’t be the whole story.

---

## The pattern (the real story the leaderboard hides)

1. Someone pays a painful cost to prove a new capability is possible.
2. Everyone else spends the next months making that capability cheap.

The leaderboard snapshot mostly shows step 1. Your analysis shows step 2.

---

## Appendix: benchmark taxonomy and cost notes (for people who want receipts)

If you want to keep this, keep it here, not in the main read:

* **v1_Private_Eval (100 tasks)**: Kaggle competition scoring, confidential.
* **v1_Semi_Private (100 tasks)**: verification set used for ARC-AGI-Pub style submissions.
* **v1_Public_Eval (400 tasks)**: public paper benchmark.

Costs:

* “Cost/task” is inference/run cost; training cost excluded unless explicitly stated.
* Historical estimates are labeled “(est.)”.
* If `evaluations.json` differs from older blog posts for the same run, you use `evaluations.json` for consistency and note the discrepancy.

---

## If you want this to feel “fun” on first read

Two optional additions that will make the post pop without adding caveat sludge:

1. Add a 3-sentence “scene” right after the intro:

   * “In June 2024, 43% cost ~$400/task.”
   * “In December 2024, 75.7% cost ~$200/task.”
   * “In 2025, those brackets got obliterated by cents-per-task runs.”
     That instantly frames the narrative as motion.
