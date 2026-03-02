#!/usr/bin/env python3
"""
Real Estate Pricing Agent
Uses Claude AI + web search to estimate fair property prices.
"""

import anthropic
import json

client = anthropic.Anthropic()  # Uses ANTHROPIC_API_KEY env variable


def get_property_details():
    """Prompt user for property details."""
    print("\n🏠 Real Estate Pricing Agent")
    print("=" * 40)
    neighbourhood = input("📍 Address or Neighbourhood (e.g. 'Kitsilano, Vancouver'): ").strip()
    bedrooms = input("🛏  Bedrooms: ").strip()
    bathrooms = input("🚿 Bathrooms: ").strip()
    sqft = input("📐 Square footage: ").strip()
    return neighbourhood, bedrooms, bathrooms, sqft


def build_prompt(neighbourhood, bedrooms, bathrooms, sqft):
    """Build the research prompt for Claude."""
    return f"""You are a real estate pricing expert for the Greater Vancouver / BC area.

A user wants to know the fair market price for a property with these details:
- Location: {neighbourhood}
- Bedrooms: {bedrooms}
- Bathrooms: {bathrooms}
- Square footage: {sqft} sqft

Your task:
1. Search for current comparable listings on Realtor.ca, REW.ca, and any other relevant sources for this area
2. Search for recent sold prices in this neighbourhood if possible
3. Analyze the comparables (price per sqft, location premium, market trends)
4. Give a fair price estimate with clear reasoning

Format your final response as:
---
📊 COMPARABLE LISTINGS FOUND:
[List 3-5 similar properties with price, sqft, beds/baths]

💰 FAIR PRICE ESTIMATE:
[Your estimate as a range, e.g. $850,000 - $920,000]

🧠 REASONING:
[2-3 paragraphs explaining how you arrived at this number, price/sqft analysis, neighbourhood factors]

⚠️ CAVEATS:
[Any important disclaimers]
---
"""


def run_agent(neighbourhood, bedrooms, bathrooms, sqft):
    """Run the Claude agent with web search."""
    print("\n🔍 Researching comparable properties... (this may take 30-60 seconds)\n")

    prompt = build_prompt(neighbourhood, bedrooms, bathrooms, sqft)
    messages = [{"role": "user", "content": prompt}]

    # Agentic loop — Claude may call web search multiple times
    while True:
        response = client.messages.create(
            model="claude-sonnet-4-20250514",
            max_tokens=4000,
            tools=[{"type": "web_search_20250305", "name": "web_search"}],
            messages=messages,
        )

        # Collect any text in this response
        text_output = ""
        tool_uses = []

        for block in response.content:
            if block.type == "text":
                text_output += block.text
            elif block.type == "tool_use":
                tool_uses.append(block)

        # If Claude is done (no more tool calls), print and exit
        if response.stop_reason == "end_turn":
            print(text_output)
            break

        # If Claude wants to search, show progress and continue the loop
        if tool_uses:
            for tool in tool_uses:
                print(f"  🌐 Searching: {tool.input.get('query', '')}")

            # Append Claude's response + tool results back into messages
            messages.append({"role": "assistant", "content": response.content})

            # Build tool results
            tool_results = []
            for tool in tool_uses:
                # Claude handles the actual search — we just pass back tool_result blocks
                tool_results.append({
                    "type": "tool_result",
                    "tool_use_id": tool.id,
                    "content": "Search executed."  # Claude's API handles this internally
                })

            messages.append({"role": "user", "content": tool_results})
        else:
            # No tool use and not end_turn — just print what we have
            if text_output:
                print(text_output)
            break


def main():
    neighbourhood, bedrooms, bathrooms, sqft = get_property_details()
    run_agent(neighbourhood, bedrooms, bathrooms, sqft)
    print("\n" + "=" * 40)
    print("💡 Tip: Always verify with a licensed realtor before making offers.")
    print("=" * 40 + "\n")


if __name__ == "__main__":
    main()
