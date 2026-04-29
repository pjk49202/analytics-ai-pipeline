import duckdb
import pandas as pd
import requests

OLLAMA_URL = "http://192.168.0.24:11434/v1/chat/completions"
MODEL = "llama3.2"
DB_PATH = "C:/Users/pjkno/Documents/dbt-project/tpc_h/dev.duckdb"

def get_supplier_data(db_path):
    conn = duckdb.connect(db_path)
    df = conn.execute("SELECT * FROM main.mart_supplier_performance").df()
    conn.close()
    return df

def prepare_summary(df, top_n=5):
    top = df.nlargest(top_n, 'total_revenue')
    return top[['supplier_name', 'region_name',
                'total_revenue', 'avg_supply_cost',
                'avg_discount']].to_string(index=False)

def get_llm_insight(summary):
    response = requests.post(
        OLLAMA_URL,
        json={
            "model": MODEL,
            "messages": [
                {
                    "role": "system",
                    "content": "You are a supply chain analyst. Be concise and focus on business implications."
                },
                {
                    "role": "user",
                    "content": f"Analyze these top suppliers by revenue and highlight any concerns:\n\n{summary}"
                }
            ]
        },
        timeout=60
    )
    return response.json()["choices"][0]["message"]["content"]

if __name__ == "__main__":
    print("Fetching supplier data...")
    df = get_supplier_data(DB_PATH)

    print("Preparing summary...")
    summary = prepare_summary(df)

    print("\n=== Top 5 Suppliers ===")
    print(summary)

    print("\n=== LLM Insight ===")
    insight = get_llm_insight(summary)
    print(insight)