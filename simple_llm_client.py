"""
Cliente LLM simple que funciona sin dependencias externas problemáticas
"""

import requests
import json
import config

class SimpleLLMClient:
    def __init__(self):
        self.api_key = config.GROQ_API_KEY
        self.base_url = "https://api.groq.com/openai/v1"
        self.model = config.MODEL_NAME

    def ask(self, prompt, system_prompt=None):
        """Hacer una consulta a la API de Groq usando requests directamente"""
        try:
            headers = {
                "Authorization": f"Bearer {self.api_key}",
                "Content-Type": "application/json"
            }
            
            messages = []
            if system_prompt:
                messages.append({"role": "system", "content": system_prompt})
            messages.append({"role": "user", "content": prompt})
            
            data = {
                "model": self.model,
                "messages": messages,
                "temperature": 0.0,
                "max_tokens": 1000
            }
            
            response = requests.post(
                f"{self.base_url}/chat/completions",
                headers=headers,
                json=data,
                timeout=30
            )
            
            if response.status_code == 200:
                result = response.json()
                return result["choices"][0]["message"]["content"]
            else:
                return f"Error de API: {response.status_code} - {response.text}"
                
        except Exception as e:
            return f"Error de conexión: {str(e)}"
