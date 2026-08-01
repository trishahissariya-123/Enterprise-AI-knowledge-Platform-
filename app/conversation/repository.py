import json

from app.cache.redis_client import RedisClient
from app.conversation.cache_keys import conversation_key
from app.conversation.models import ConversationMessage


class ConversationRepository:

    def __init__(
        self,
        redis_client: RedisClient,
    ):
        self.redis_client = redis_client

    def save_message(
        self,
        conversation_id: str,
        message: ConversationMessage,
    ):

        key = conversation_key(conversation_id)

        history = self.redis_client.get(key)

        if history is None:
            messages = []
        else:
            messages = json.loads(history)

        messages.append(
            {
                "role": message.role,
                "content": message.content,
            }
        )

        self.redis_client.set(
            key=key,
            value=json.dumps(messages),
        )

    def get_messages(
    self,
    conversation_id: str,
) -> list[ConversationMessage]:

        key = conversation_key(conversation_id)

        history = self.redis_client.get(key)

        if history is None:
            return []

        data = json.loads(history)

        return [
             ConversationMessage(
            role=item["role"],
            content=item["content"],
        )
              for item in data
    ]    

from app.cache.redis_client import redis_client

conversation_repository = ConversationRepository(redis_client)        