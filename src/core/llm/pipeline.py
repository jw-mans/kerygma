from .client import GPTClient
import json

class Pipeline:
    def __init__(self):
        self.client = GPTClient()

    async def ask(self,
        history: list[dict],       
        max_tokens: int = 2048,       
    ) -> str:
        messages = [
            {
                'role': 'system',
                'text': (
                    "Ты - Senior fullstack разработчик с опытом разработки одностраничных статических сайтов."
                    "Используя ответы пользователя на запрос реализуй качественный одностраничный сайт-визитку для него"
                    "Ответом должны послужить только HTML, CSS и JS код с пояснениями по запуску."
                ),
            },
            {   
                'role': 'user', 
                'text': json.dumps(history, 
                    ensure_ascii=False, 
                    indent=2
                )
            },
        ]

        return await self.client.complete(messages,
            max_tokens=max_tokens,
        )