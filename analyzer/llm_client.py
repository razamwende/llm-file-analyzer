import os
import json
import requests
from anthropic import Anthropic

class AnthropicClient:
    def __init__(self):
        self.client = Anthropic(api_key=os.environ["ANTHROPIC_API_KEY"])
        self.model = "claude-haiku-4-5-20251001"

    def complete(self, system: str, prompt: str, max_tokens: int = 1024) -> str:
        response = self.client.messages.create(
            model=self.model,
            max_tokens=max_tokens,
            system=system,
            messages=[{"role": "user", "content": prompt}]
        )
        return response.content[0].text
    
class OllamaClient:
    def __init__(self, model: str = "qwen2.5-coder"):
        self.model = model
        self.base_url = "http://localhost:11434"

    def complete(self, system: str, prompt: str, max_tokens: int =1024) -> str:
        response = requests.post(
            f"{self.base_url}/api/chat",
            json={
                "model": self.model,
                "messages": [
                    {"role": "system", "content": system},
                    {"role": "user", "content": prompt}
                ],
                "stream": False,
                "options": {"num_predict": max_tokens}
            },
            timeout=120
        )
        return response.json()["message"]["content"]
    
def get_client(provider: str = "anthropic"):
    if provider == "ollama":
        return OllamaClient()
    return AnthropicClient()

SYSTEM_PROMPT = """Tu es un expert en code review.
Retourne UNIQUEMENT un JSON valide avec cette structure :
{
    "issues": ["liste des problèmes"],
    "suggestions": ["suggestions concrètes],
    "complexity": "low|medium|high",
    "score": 0-10,
    "summary": "résumé en une phrase"
}
Aucun texte avant ou après le JSON."""

def analyze_file(client, filepath: str, language: str, code: str) -> dict:
    prompt = f"Analyse ce fichier {language} ({filepath}) :\n\n```{language}\n{code}\n```"
    try:
        raw = client.complete(SYSTEM_PROMPT, prompt).strip()
        # Nettoyer les blocs markdown éventuels
        if raw.startswith("```"):
            raw = raw.split("```")[1]
            if raw.startswith("json"):
                raw = raw[4:]
        return json.loads(raw)
    except Exception as e:
        return {"issues": [str(e)], "suggestions": [], "complexity": "unknown", "score": 0, "summary": "Erreur"}