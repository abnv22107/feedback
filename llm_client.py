from __future__ import annotations
import json
import os
from dataclasses import dataclass
from typing import Any, Dict, List, Literal, Optional
from dotenv import load_dotenv
from groq import Groq


Role = Literal["system", "user", "assistant"]


@dataclass
class ChatMessage:
    role: Role
    content: str

load_dotenv()

DEFAULT_MODEL = os.getenv("GROQ_MODEL", "llama-3.3-70b-versatile")


class LlmClient:

    def __init__(
        self,
        *,
        api_key: Optional[str] = None,
        model: str = DEFAULT_MODEL,
        temperature: float = 0.6,
        max_tokens: int = 800,
    ) -> None:
        api_key = api_key or os.getenv("GROQ_API_KEY")
        if not api_key:
            raise RuntimeError(
                "API_KEY is required. Set it in your environment or pass api_key to LlmClient."
            )

        self._client = Groq(api_key=api_key)
        self.model = model
        self.temperature = temperature
        self.max_tokens = max_tokens

    def generate_json_response(self, messages: List[ChatMessage]) -> Dict[str, Any]:
        completion = self._client.chat.completions.create(
            model=self.model,
            temperature=self.temperature,
            max_tokens=self.max_tokens,
            messages=[m.__dict__ for m in messages],
        )

        content = completion.choices[0].message.content or ""
        text = str(content)

        try:
            return json.loads(text)
        except json.JSONDecodeError:
            return {"feedbackText": text}

