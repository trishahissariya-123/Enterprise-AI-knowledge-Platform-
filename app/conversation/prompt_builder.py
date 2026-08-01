from app.conversation.models import ConversationMessage


class ConversationPromptBuilder:

    def build(
        self,
        messages: list[ConversationMessage],
        current_question: str,
    ) -> str:

        conversation = ""

        for message in messages:
            conversation += (
                f"{message.role.title()}: {message.content}\n"
            )

        conversation += (
            f"User: {current_question}\n"
        )

        return conversation


conversation_prompt_builder = ConversationPromptBuilder()