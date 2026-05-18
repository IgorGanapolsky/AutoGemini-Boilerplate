import requests
import json

token = "sk_9c8ff426e81bf557b6413721f62b12e13083ef1069a35a9a6ef694889695483b"
url = "https://zernio.com/api/v1/posts"
headers = {
    "Authorization": f"Bearer {token}",
    "Content-Type": "application/json",
    "Accept": "application/json"
}

payload = {
    "platforms": [
        {
            "platform": "reddit",
            "accountId": "69c14c746cb7b8cf4c91bdb7",
            "platformSpecificData": {
                "subreddit": "AndroidAutomotive"
            }
        }
    ],
    "title": "I built a boilerplate to integrate Gemini AI into Android Auto (androidx.car.app)",
    "content": "Hey everyone, I've been experimenting with the new `androidx.car.app` library and found the template constraints and host validation to be quite a hurdle. I built and open-sourced a boilerplate that handles the setup and integrates Google's Generative AI SDK (Gemini) for voice-first automotive experiences. Features: Host validation, ListTemplate, Navigation, and Gemini integration. GitHub: https://github.com/IgorGanapolsky/AutoGemini-Boilerplate",
    "publishNow": True
}

response = requests.post(url, headers=headers, json=payload)
print(response.status_code)
print(json.dumps(response.json(), indent=2))
