from dataclasses import dataclass


@dataclass
class ConversationMessage:
    role: str
    content: str