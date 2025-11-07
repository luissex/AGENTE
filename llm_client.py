from groq import Client
import config

class LLMClient:
    def __init__(self):
        self.client = Client(api_key=config.GROQ_API_KEY)

    def ask(self, prompt, system_prompt=None):
        messages = []
        if system_prompt:
            messages.append({"role": "system", "content": system_prompt})
        messages.append({"role": "user", "content": prompt})
        resp = self.client.chat.completions.create(
            model=config.MODEL_NAME,
            messages=messages,
            temperature=0.0
        )
        # Ajustar según respuesta: en el SDK la estructura puede variar
        return resp.choices[0].message.content
