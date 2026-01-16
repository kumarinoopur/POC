from fastapi import FastAPI, Request
from datetime import datetime

app = FastAPI(title="AGUI Greeting Agent")

def get_greeting():
    hour = datetime.now().hour

    if 5 <= hour < 12:
        return "Good morning ☀️"
    elif 12 <= hour < 17:
        return "Good afternoon 🌤️"
    elif 17 <= hour < 21:
        return "Good evening 🌆"
    else:
        return "Good night 🌙"

@app.post("/agui")
async def agui_handler(request: Request):
    body = await request.json()

    greeting = get_greeting()

    # AGUI-compatible response
    return {
        "messages": [
            {
                "role": "assistant",
                "content": greeting
            }
        ]
    }

@app.get("/")
def health_check():
    return {"status": "AGUI Greeting Agent running"}
