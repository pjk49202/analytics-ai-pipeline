# Analytics AI Pipeline

End-to-end pipeline connecting dbt-modeled data to a local LLM
for automated insight generation.

## Stack
- dbt + DuckDB (data modeling layer)
- pandas (transformation and summarization)
- Ollama / llama3.2 (local LLM - zero API cost)
- Python requests (API integration)

## What it does
Pulls supplier performance data from a dbt mart, prepares a
focused summary using pandas, and generates plain-English
business insights using a locally hosted LLM.

## Pipeline Architecture
DuckDB (dbt mart) → pandas (transform) → Ollama/llama3.2 → insight

## Example Output
Given top 5 suppliers by revenue, the model identified:
- Geographic concentration risk (4/5 suppliers in Africa)
- Supply chain vulnerability from regional dependence
- Pricing inconsistencies across suppliers
- Recommendations for diversification and risk monitoring

## Infrastructure
Local LLM running on homelab server via Ollama.
No external API calls. No data leaves the local network.
