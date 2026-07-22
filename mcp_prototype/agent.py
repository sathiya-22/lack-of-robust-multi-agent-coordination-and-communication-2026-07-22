from abc import ABC, abstractmethod
from typing import List, Dict
from mcp_prototype.message import Message

class Agent(ABC):
    """Abstract base class for an agent in the Multi-Agent Coordination Protocol."""
    def __init__(self, agent_id: str):
        self.agent_id = agent_id
        self._inbox: List[Message] = []

    def receive_message(self, message: Message):
        """Adds a message to the agent's inbox."""
        self._inbox.append(message)

    def get_inbox(self) -> List[Message]:
        """Returns the current messages in the agent's inbox."""
        return self._inbox

    def clear_inbox(self):
        """Clears all messages from the agent's inbox."""
        self._inbox.clear()

    @abstractmethod
    def act(self, broker: 'MessageBroker') -> None:
        """Defines the agent's behavior, including sending messages via the broker."""
        pass

class SimpleAgent(Agent):
    """A concrete agent implementation for demonstration."""
    def act(self, broker: 'MessageBroker') -> None:
        print(f"Agent {self.agent_id} acting.")
        for msg in self.get_inbox():
            print(f"  Agent {self.agent_id} received: {msg.content} from {msg.sender_id} on topic {msg.topic}")
            if msg.topic == "request_info":
                response_content = f"Info from {self.agent_id} regarding '{msg.content}'"
                response_msg = Message(
                    sender_id=self.agent_id,
                    receiver_id=msg.sender_id,
                    topic="info_response",
                    content=response_content
                )
                broker.send_message(response_msg)
        self.clear_inbox()

class InitiatorAgent(Agent):
    """An agent that initiates communication."""
    def act(self, broker: 'MessageBroker') -> None:
        print(f"Agent {self.agent_id} acting.")
        if not self.get_inbox(): # Only send if no pending responses
            print(f"  Agent {self.agent_id} initiating request to Agent_B.")
            request_msg = Message(
                sender_id=self.agent_id,
                receiver_id="Agent_B",
                topic="request_info",
                content="current system status"
            )
            broker.send_message(request_msg)
        else:
            for msg in self.get_inbox():
                print(f"  Agent {self.agent_id} received response: {msg.content} from {msg.sender_id} on topic {msg.topic}")
            self.clear_inbox()
