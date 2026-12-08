
import os

from dotenv import load_dotenv
from fastapi import FastAPI
from fastapi.middleware.cors import CORSMiddleware
from fastapi.responses import FileResponse
from anthropic import Anthropic
from pydantic import BaseModel

load_dotenv()

app = FastAPI(title="AI Consultant")

app.add_middleware(
    CORSMiddleware,
    allow_origins=["*"],
    allow_credentials=False,
    allow_methods=["*"],
    allow_headers=["*"],
)


class ChatRequest(BaseModel):
    message: str


@app.get("/")
async def home():
    return FileResponse("index.html")


@app.post("/chat")
async def chat(request: ChatRequest):
    api_key = os.getenv("OPENAI_API_KEY")

    if not api_key:
        return {"error": "API key is not configured"}

    try:
        client = Anthropic(
            api_key=api_key,
            base_url="https://gptunnel.ru"
        )

        response = client.messages.create(
            model="claude-5.5-haiku",
            max_tokens=11000,
            system=(
                "You are a helpful and professional business consultant. "
                "Answer clearly and politely."
            ),
            messages=[
                {
                    "role": "user",
                    "content": request.message
                }
            ]
        )

        return {
            "reply": response.content[0].text
        }

    except Exception as e:
        print("Claude API error:", str(e))
        return {"error": "Не удалось получить ответ от AI."}
        

