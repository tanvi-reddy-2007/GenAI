# cost_calculator.py

# Example Gemini 3.8 Flash rates per 1 million tokens (USD).
# These are standard paid-tier rates listed through Dec 31, 2026.
# Free-tier usage may have no API charge.

PRICING = {
    "gemini-3.8-flash": {
        "input": 0.75,
        "output": 3.75
    }
}


def calculate_cost(provider, model, input_tokens, output_tokens):

    rates = PRICING.get(model)

    if rates is None:
        return None

    input_cost = (
        input_tokens * rates["input"]
    ) / 1_000_000

    output_cost = (
        output_tokens * rates["output"]
    ) / 1_000_000

    total_cost = input_cost + output_cost

    return round(total_cost, 10)