#!/usr/bin/env python3
"""
Historical LLM API Pricing Database

Sources:
- https://reasoningengine.ai/p/llms-price-reduction-timeline
- https://mem0.ai/timeline
- https://epoch.ai/data-insights/llm-inference-price-trends
- https://www.nebuly.com/blog/openai-gpt-4-api-pricing
"""

from datetime import date
from dataclasses import dataclass

@dataclass
class PricePoint:
    """A price point for a model at a specific date"""
    date: date
    input_mtok: float  # $ per 1M input tokens
    output_mtok: float  # $ per 1M output tokens

    @property
    def avg_mtok(self) -> float:
        """Average of input/output (rough approximation)"""
        return (self.input_mtok + self.output_mtok) / 2


# Historical pricing timeline - prices per 1M tokens
# Format: list of (date, input_price, output_price)
HISTORICAL_PRICES = {
    # =========================================================================
    # OpenAI GPT-3.5
    # =========================================================================
    "gpt-3.5": [
        PricePoint(date(2022, 11, 1), 20.0, 20.0),      # text-davinci-003 launch
        PricePoint(date(2023, 3, 1), 2.0, 2.0),         # gpt-3.5-turbo launch (10x reduction)
        PricePoint(date(2023, 6, 1), 1.5, 2.0),         # 25% input reduction
        PricePoint(date(2023, 11, 1), 1.0, 2.0),        # further input reduction
        PricePoint(date(2024, 1, 1), 0.5, 1.5),         # another reduction
        PricePoint(date(2025, 1, 1), 0.5, 1.5),         # current
    ],

    # =========================================================================
    # OpenAI GPT-4
    # =========================================================================
    "gpt-4": [
        PricePoint(date(2023, 3, 14), 30.0, 60.0),      # GPT-4 launch
        PricePoint(date(2023, 11, 6), 10.0, 30.0),      # GPT-4-turbo (DevDay)
        PricePoint(date(2024, 5, 13), 5.0, 15.0),       # GPT-4o launch
        PricePoint(date(2024, 8, 6), 2.5, 10.0),        # GPT-4o price drop
        PricePoint(date(2025, 1, 1), 2.5, 10.0),        # current
    ],

    "gpt-4o": [
        PricePoint(date(2024, 5, 13), 5.0, 15.0),       # launch
        PricePoint(date(2024, 8, 6), 2.5, 10.0),        # price drop
        PricePoint(date(2025, 1, 1), 2.5, 10.0),        # current
    ],

    "gpt-4o-mini": [
        PricePoint(date(2024, 7, 18), 0.15, 0.6),       # launch
        PricePoint(date(2025, 1, 1), 0.15, 0.6),        # current
    ],

    "o1": [
        PricePoint(date(2024, 9, 12), 15.0, 60.0),      # o1-preview launch
        PricePoint(date(2024, 12, 5), 15.0, 60.0),      # o1 full launch
        PricePoint(date(2025, 1, 1), 15.0, 60.0),       # current
    ],

    "o1-mini": [
        PricePoint(date(2024, 9, 12), 3.0, 12.0),       # launch
        PricePoint(date(2025, 1, 31), 1.1, 4.4),        # price drop
        PricePoint(date(2025, 6, 1), 1.1, 4.4),         # current
    ],

    "o3-mini": [
        PricePoint(date(2025, 1, 31), 1.1, 4.4),        # launch
        PricePoint(date(2025, 6, 1), 1.1, 4.4),         # current
    ],

    # =========================================================================
    # Anthropic Claude
    # =========================================================================
    "claude-2": [
        PricePoint(date(2023, 7, 11), 8.0, 24.0),       # Claude 2.0 launch
        PricePoint(date(2023, 11, 21), 8.0, 24.0),      # Claude 2.1
        PricePoint(date(2025, 1, 1), 8.0, 24.0),        # current (deprecated)
    ],

    "claude-instant": [
        PricePoint(date(2023, 3, 14), 1.63, 5.51),      # launch
        PricePoint(date(2025, 1, 1), 0.8, 2.4),         # current estimate
    ],

    "claude-3-opus": [
        PricePoint(date(2024, 3, 4), 15.0, 75.0),       # launch
        PricePoint(date(2025, 1, 1), 15.0, 75.0),       # current
    ],

    "claude-3-sonnet": [
        PricePoint(date(2024, 3, 4), 3.0, 15.0),        # launch
        PricePoint(date(2025, 1, 1), 3.0, 15.0),        # current
    ],

    "claude-3-haiku": [
        PricePoint(date(2024, 3, 4), 0.25, 1.25),       # launch
        PricePoint(date(2025, 1, 1), 0.25, 1.25),       # current
    ],

    "claude-3.5-sonnet": [
        PricePoint(date(2024, 6, 20), 3.0, 15.0),       # launch
        PricePoint(date(2025, 1, 1), 3.0, 15.0),        # current
    ],

    "claude-3.5-haiku": [
        PricePoint(date(2024, 10, 22), 0.8, 4.0),       # launch
        PricePoint(date(2025, 1, 1), 0.8, 4.0),         # current
    ],

    "claude-3.7-sonnet": [
        PricePoint(date(2025, 2, 24), 3.0, 15.0),       # launch
        PricePoint(date(2025, 6, 1), 3.0, 15.0),        # current
    ],

    # =========================================================================
    # Google Gemini
    # =========================================================================
    "gemini-1.5-pro": [
        PricePoint(date(2024, 2, 15), 3.5, 10.5),       # launch
        PricePoint(date(2024, 9, 15), 1.25, 5.0),       # price drop
        PricePoint(date(2025, 1, 1), 1.25, 5.0),        # current
    ],

    "gemini-1.5-flash": [
        PricePoint(date(2024, 5, 14), 0.35, 1.05),      # launch
        PricePoint(date(2025, 1, 1), 0.075, 0.3),       # current (big drop)
    ],

    "gemini-2.0-flash": [
        PricePoint(date(2024, 12, 11), 0.1, 0.4),       # launch
        PricePoint(date(2025, 1, 1), 0.1, 0.4),         # current
    ],

    # =========================================================================
    # Other providers
    # =========================================================================
    "mixtral-8x7b": [
        PricePoint(date(2023, 12, 11), 0.7, 0.7),       # launch
        PricePoint(date(2024, 2, 1), 0.27, 0.27),       # DeepInfra/Groq prices
        PricePoint(date(2025, 1, 1), 0.24, 0.24),       # current
    ],

    "deepseek-r1": [
        PricePoint(date(2025, 1, 22), 0.55, 2.19),      # launch
        PricePoint(date(2025, 6, 1), 0.55, 2.19),       # current
    ],

    "llama-3.1-405b": [
        PricePoint(date(2024, 7, 23), 3.0, 3.0),        # launch (hosted)
        PricePoint(date(2025, 1, 1), 1.0, 1.0),         # current estimate
    ],
}


def get_price_at_date(model_family: str, query_date: date) -> PricePoint | None:
    """Get the price for a model family at a specific date"""
    if model_family not in HISTORICAL_PRICES:
        return None

    prices = HISTORICAL_PRICES[model_family]
    # Find the price point that was active at query_date
    active_price = None
    for price in prices:
        if price.date <= query_date:
            active_price = price
        else:
            break
    return active_price


def get_current_price(model_family: str) -> PricePoint | None:
    """Get the current price for a model family"""
    if model_family not in HISTORICAL_PRICES:
        return None
    return HISTORICAL_PRICES[model_family][-1]


def calculate_price_multiplier(model_family: str, historical_date: date) -> float:
    """
    Calculate how much more expensive the API was at historical_date vs now.
    Returns multiplier where historical_cost / multiplier = current_cost
    """
    historical = get_price_at_date(model_family, historical_date)
    current = get_current_price(model_family)

    if not historical or not current:
        return 1.0

    # Use average of input/output prices
    historical_avg = historical.avg_mtok
    current_avg = current.avg_mtok

    if current_avg == 0:
        return 1.0

    return historical_avg / current_avg


def map_model_to_family(model_id: str) -> str | None:
    """Map a specific model ID to its pricing family"""
    model_lower = model_id.lower()

    # OpenAI
    if "gpt-5" in model_lower:
        return "gpt-4"  # Use GPT-4 pricing as proxy (scaled)
    if "gpt-4o-mini" in model_lower:
        return "gpt-4o-mini"
    if "gpt-4o" in model_lower or "gpt-4.5" in model_lower:
        return "gpt-4o"
    if "gpt-4" in model_lower:
        return "gpt-4"
    if "gpt-3.5" in model_lower or "gpt-3" in model_lower:
        return "gpt-3.5"
    if "o3-mini" in model_lower or "o4-mini" in model_lower:
        return "o3-mini"
    if "o1-mini" in model_lower:
        return "o1-mini"
    if "o1" in model_lower or "o3" in model_lower:
        return "o1"

    # Anthropic
    if "claude-3.7" in model_lower or "claude 3.7" in model_lower:
        return "claude-3.7-sonnet"
    if "claude-3.5-sonnet" in model_lower or "claude 3.5 sonnet" in model_lower:
        return "claude-3.5-sonnet"
    if "claude-3.5-haiku" in model_lower or "claude 3.5 haiku" in model_lower:
        return "claude-3.5-haiku"
    if "opus-4" in model_lower or "claude-4" in model_lower or "opus 4" in model_lower:
        return "claude-3-opus"  # Use Opus 3 as proxy
    if "sonnet-4" in model_lower or "sonnet 4" in model_lower:
        return "claude-3.5-sonnet"  # Use Sonnet 3.5 as proxy
    if "haiku-4" in model_lower or "haiku 4" in model_lower:
        return "claude-3.5-haiku"
    if "opus" in model_lower:
        return "claude-3-opus"
    if "sonnet" in model_lower:
        return "claude-3-sonnet"
    if "haiku" in model_lower:
        return "claude-3-haiku"
    if "claude-2" in model_lower or "claude 2" in model_lower:
        return "claude-2"
    if "claude" in model_lower:
        return "claude-3-sonnet"  # default

    # Google
    if "gemini-2" in model_lower or "gemini 2" in model_lower:
        return "gemini-2.0-flash"
    if "gemini-1.5-flash" in model_lower or "gemini 1.5 flash" in model_lower:
        return "gemini-1.5-flash"
    if "gemini-1.5-pro" in model_lower or "gemini 1.5 pro" in model_lower:
        return "gemini-1.5-pro"
    if "gemini-3" in model_lower or "gemini 3" in model_lower:
        return "gemini-1.5-pro"  # proxy
    if "gemini" in model_lower:
        return "gemini-1.5-pro"

    # Others
    if "mixtral" in model_lower:
        return "mixtral-8x7b"
    if "deepseek" in model_lower or "r1" in model_lower:
        return "deepseek-r1"
    if "llama" in model_lower:
        return "llama-3.1-405b"
    if "grok" in model_lower:
        return "gpt-4"  # proxy

    return None


def print_price_timeline():
    """Print the full price timeline"""
    print("=" * 80)
    print("LLM API HISTORICAL PRICING TIMELINE")
    print("=" * 80)

    # Collect all events
    events = []
    for family, prices in HISTORICAL_PRICES.items():
        for p in prices:
            events.append((p.date, family, p.input_mtok, p.output_mtok))

    events.sort(key=lambda x: x[0])

    print(f"\n{'Date':<12} {'Model Family':<20} {'Input/MTok':>12} {'Output/MTok':>12}")
    print("-" * 60)

    for event_date, family, inp, out in events:
        print(f"{event_date.isoformat():<12} {family:<20} ${inp:>10.2f} ${out:>10.2f}")


def print_price_drops():
    """Print summary of major price drops"""
    print("\n" + "=" * 80)
    print("MAJOR PRICE DROPS (Multiplier = how much cheaper today vs then)")
    print("=" * 80)

    for family in ["gpt-4", "gpt-3.5", "claude-3-opus", "claude-3-sonnet", "gemini-1.5-pro"]:
        if family not in HISTORICAL_PRICES:
            continue

        prices = HISTORICAL_PRICES[family]
        first = prices[0]
        last = prices[-1]

        multiplier = first.avg_mtok / last.avg_mtok if last.avg_mtok > 0 else 1

        print(f"\n{family}:")
        print(f"  {first.date}: ${first.avg_mtok:.2f}/MTok avg")
        print(f"  {last.date}: ${last.avg_mtok:.2f}/MTok avg")
        print(f"  → {multiplier:.1f}x cheaper today")


if __name__ == "__main__":
    print_price_timeline()
    print_price_drops()
