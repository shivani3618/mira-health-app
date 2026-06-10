import requests, os

def predict_health(glucose, haemoglobin, cholesterol):
    prompt = f"""You are a medical AI assistant. Based on these blood test values:
- Glucose: {glucose} mg/dL
- Haemoglobin: {haemoglobin} g/dL
- Cholesterol: {cholesterol} mg/dL

Provide a concise (2-3 sentence) health assessment. Mention possible risks and
whether values are normal, borderline, or concerning. This is for screening only."""

    headers = {
        "Authorization": f"Bearer {os.getenv('AI_API_KEY')}",
        "Content-Type": "application/json",
        "HTTP-Referer": "http://localhost:8080",
        "X-Title": "MIRA Health App"
    }
    body = {
        "model": "google/gemma-4-31b-it:free",
        "messages": [{"role": "user", "content": prompt}]
    }
    try:
        r = requests.post(
            "https://openrouter.ai/api/v1/chat/completions",
            json=body, headers=headers, timeout=30
        )
        response_json = r.json()
        print("API Response:", response_json)
        if "choices" in response_json:
            return response_json["choices"][0]["message"]["content"].strip()
        elif "error" in response_json:
            return f"API Error: {response_json['error']['message']}"
        else:
            return f"Unexpected response: {str(response_json)}"
    except Exception as e:
        return f"AI service unavailable: {str(e)}"