from dataclasses import dataclass
from typing import Any

@dataclass
class Message:
    """Represents a message sent between agents."""
    sender_id: str
    receiver_id: str
    topic: str
    content: Any
