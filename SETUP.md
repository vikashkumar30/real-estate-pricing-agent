# 🏠 Real Estate Pricing Agent — Setup Guide

## Prerequisites

- Python 3.8+ installed (python.org)
- An Anthropic API key (console.anthropic.com)

---

## 1. Install the Anthropic library

Open your Terminal (Mac) or Command Prompt (Windows) and run:

```
pip install anthropic
```

## 2. Set your API key

**Mac/Linux:**

```bash
export ANTHROPIC_API_KEY="sk-ant-your-key-here"
```

**Windows (Command Prompt):**

```cmd
set ANTHROPIC_API_KEY=sk-ant-your-key-here
```

**Windows (PowerShell):**

```powershell
$env:ANTHROPIC_API_KEY="sk-ant-your-key-here"
```

## 3. Run the agent

```bash
python real_estate_agent.py
```

---

## Example Session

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
...

💰 FAIR PRICE ESTIMATE: $880,000 - $950,000
...
```

---

## Notes

- Each search uses Anthropic API credits (~$0.05-0.15 per query)
- Results are based on publicly available listings at time of search
- Always consult a licensed realtor before making purchase decisions
