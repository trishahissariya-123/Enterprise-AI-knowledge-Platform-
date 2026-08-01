from app.conversation.models import ConversationMessage
from app.conversation.repository import ConversationRepository


class ConversationService:

    def __init__(
        self,
        repository: ConversationRepository,
    ):
        self.repository = repository

    def save_message(
        self,
        conversation_id: str,
        role: str,
        content: str,
    ):

        self.repository.save_message(
            conversation_id=conversation_id,
            message=ConversationMessage(
                role=role,
                content=content,
            ),
        )

    def get_messages(
    self,
    conversation_id: str,
):

          return self.repository.get_messages(
        conversation_id,
    )    

from app.conversation.repository import conversation_repository

conversation_service = ConversationService(
    conversation_repository,
)        