from typing import Dict, List
from mcp_prototype.message import Message
from mcp_prototype.agent import Agent

class MessageBroker:
    """
    Acts as a central communication hub for agents.
    It routes messages between registered agents.
    """
    def __init__(self):
        self._agents: Dict[str, Agent] = {}
        self._message_queue: List[Message] = []

    def register_agent(self, agent: Agent):
        """Registers an agent with the broker."""
        if agent.agent_id in self._agents:
            raise ValueError(f"Agent with ID '{agent.agent_id}' already registered.")
        self._agents[agent.agent_id] = agent
        print(f"Broker: Agent '{agent.agent_id}' registered.")

    def send_message(self, message: Message):
        """Adds a message to the broker's queue for delivery."""
        if not message.sender_id in self._agents:
            raise ValueError(f"Sender agent with ID '{message.sender_id}' is not registered.")
        self._message_queue.append(message)
        print(f"Broker: Message from '{message.sender_id}' to '{message.receiver_id}' on topic '{message.topic}' queued.")

    def deliver_messages(self):
        """Processes the message queue and delivers messages to their respective agents."""
        print("Broker: Delivering messages...")
        current_queue = self._message_queue
        self._message_queue = [] # Clear queue for next cycle

        for message in current_queue:
            receiver = self._agents.get(message.receiver_id)
            if receiver:
                receiver.receive_message(message)
                print(f"  Broker: Delivered message to '{message.receiver_id}'.")
            else:
                print(f"  Broker: Warning - Receiver '{message.receiver_id}' not found for message: {message}")
