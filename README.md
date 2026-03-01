# 🏠 Real Estate Pricing Agent

An AI-powered command-line agent that researches live property listings and estimates fair market prices for homes in the Greater Vancouver / BC area.

Built with the [Anthropic Claude API](https://www.anthropic.com) and Claude's native web search tool.

---

## ✨ Features

- 🔍 **Live web search** — crawls Realtor.ca, REW.ca, and other sources in real time
- 💰 **Fair price estimate** — returns a price range with full reasoning
- 📊 **Comparable listings** — finds 3–5 similar properties to back up the estimate
- 🧠 **AI-powered analysis** — price/sqft breakdown, neighbourhood factors, market trends
- ⚡ **Simple CLI** — just answer 4 questions and get results in ~30 seconds

---

## 🖥️ Demo

```
🏠 Real Estate Pricing Agent
========================================
📍 Address or Neighbourhood: Kitsilano, Vancouver
🛏  Bedrooms: 2
🚿 Bathrooms: 2
📐 Square footage: 950

🔍 Researching comparable properties...

  🌐 Searching: 2 bedroom condo Kitsilano Vancouver 2026
  🌐 Searching: recent sold prices Kitsilano condo 950 sqft

📊 COMPARABLE LISTINGS FOUND:
  • 2bd/2ba, 940 sqft — Kitsilano — $899,000
  • 2bd/2ba, 960 sqft — Kitsilano — $925,000
  • 2bd/1ba, 910 sqft — Kitsilano — $849,000

💰 FAIR PRICE ESTIMATE: $880,000 – $950,000

🧠 REASONING:
  Comparable units in Kitsilano are trading at ~$930–$970/sqft.
  At 950 sqft, this places the property between $883,500–$921,500.
  Strong demand in the neighbourhood and proximity to the beach
  support the higher end of the range...

⚠️ CAVEATS:
  Estimates are based on publicly available listings. Always verify
  with a licensed realtor before making an offer.
```

---

## 🚀 Getting Started

### Prerequisites
- Python 3.8+
- An Anthropic API key → [console.anthropic.com](https://console.anthropic.com)

### Installation

```bash
# 1. Clone the repo
git clone https://github.com/YOUR_USERNAME/real-estate-pricing-agent.git
cd real-estate-pricing-agent

# 2. Install dependencies
pip install -r requirements.txt

# 3. Set your API key
export ANTHROPIC_API_KEY="sk-ant-your-key-here"

# 4. Run the agent
python real_estate_agent.py
```

---

## 📁 Project Structure

```
real-estate-pricing-agent/
├── real_estate_agent.py   # Main agent script
├── requirements.txt       # Python dependencies
├── .gitignore             # Excludes secrets and junk files
└── README.md              # You're reading it!
```

---

## 🔧 How It Works

1. User provides property details (neighbourhood, beds, baths, sqft)
2. Claude receives the query and decides what to search
3. The agent runs an **agentic loop** — Claude calls web search multiple times, reads results, and refines its analysis
4. Claude synthesizes comparables into a final price estimate with reasoning

```
User Input → Claude Agent → Web Search (multiple rounds) → Price Estimate
```

---

## ⚠️ Disclaimer

This tool is for **informational purposes only**. Estimates are based on publicly available data at the time of the search. Always consult a licensed real estate professional before making purchase or sale decisions.

---

## 🛠️ Built With

- [Python 3](https://python.org)
- [Anthropic Claude API](https://docs.anthropic.com)
- Claude's native `web_search` tool

---

## 📄 License

MIT License — feel free to use, modify, and share.
