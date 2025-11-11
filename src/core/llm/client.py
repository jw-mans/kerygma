
import httpx
import requests

from ...config.settings import settings

class GPTClient:
    def __init__(self,
        api_key: str = settings.get_yandex_api_key(), 
        api_model_uri: str = settings.get_yandex_api_model_uri(),
        api_url: str = settings.get_yandex_api_url()
    ):
        self.api_key = api_key
        self.api_model_uri = api_model_uri
        self.api_url = api_url
    
    async def complete(self,
        messages: list[dict],
        temperature: float = 0.6,
        max_tokens: int = 2048,
        stream: bool = False,    
    ) -> str:
        
        payload = {
            "modelUri": self.api_model_uri,
            "completionOptions": {
                "stream": stream,
                "maxTokens": max_tokens,
                "temperature": temperature,
            },
            "messages": messages
        }

        headers = {
            "Content-Type": "application/json",
            "Authorization": f"Api-Key {self.api_key}"
        }

        async with httpx.AsyncClient(timeout=60) as client:
            response = await client.post(self.api_url, 
                json=payload, 
                headers=headers
            )

        try:
            data = response.json()['result']['alternatives'][0]['message']['text']
            return data.strip()
        except (KeyError, IndexError, TypeError):
            raise Exception(f"Unable to get text: {data}")
			