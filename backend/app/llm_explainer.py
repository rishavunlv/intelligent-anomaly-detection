import ollama

def explain_anomalies(count):
    prompt = f"""
You are an AI system monitoring tool.

Explain why detecting {count} anomalies in a dataset is important.
Keep it short and professional.
"""

    response = ollama.chat(
        model="mistral",
        messages=[{"role": "user", "content": prompt}]
    )

    return response["message"]["content"]