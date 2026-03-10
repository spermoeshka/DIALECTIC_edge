import urllib.request
import json

API_KEY = input("Вставь Gemini ключ: ").strip()

# Пробуем разные названия моделей
models = [
    "gemini-2.0-flash",
    "gemini-2.0-flash-lite",
    "gemini-1.5-flash-latest",
    "gemini-pro",
]

for model in models:
    url = f"https://generativelanguage.googleapis.com/v1beta/models/{model}:generateContent?key={API_KEY}"
    data = json.dumps({
        "contents": [{"parts": [{"text": "Say OK"}]}],
        "generationConfig": {"maxOutputTokens": 10}
    }).encode()
    req = urllib.request.Request(url, data=data,
        headers={"Content-Type": "application/json"}, method="POST")
    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            result = json.loads(resp.read())
            text = result["candidates"][0]["content"]["parts"][0]["text"]
            print(f"✅ Работает! Модель: {model} | Ответ: {text}")
            break
    except urllib.error.HTTPError as e:
        print(f"❌ {model}: {e.code}")
    except Exception as e:
        print(f"❌ {model}: {e}")