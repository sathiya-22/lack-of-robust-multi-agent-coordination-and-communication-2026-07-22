from mcp_prototype.agent import SimpleAgent, InitiatorAgent
from mcp_prototype.broker import MessageBroker

def main():
    print("--- Starting Multi-Agent Coordination Protocol Prototype ---")

    broker = MessageBroker()

    # Register agents
    agent_a = InitiatorAgent("Agent_A")
    agent_b = SimpleAgent("Agent_B")
    agent_c = SimpleAgent("Agent_C")

    broker.register_agent(agent_a)
    broker.register_agent(agent_b)
    broker.register_agent(agent_c)

    print("\n--- Simulation Cycle 1 ---")
    # Agent_A acts, sending a message
    agent_a.act(broker)
    # Broker delivers messages
    broker.deliver_messages()

    print("\n--- Simulation Cycle 2 ---")
    # Agent_B acts, potentially responding to Agent_A
    agent_b.act(broker)
    # Agent_C acts (no incoming messages, so no action)
    agent_c.act(broker)
    # Broker delivers messages
    broker.deliver_messages()

    print("\n--- Simulation Cycle 3 ---")
    # Agent_A acts, potentially receiving a response
    agent_a.act(broker)
    # Broker delivers messages (if any)
    broker.deliver_messages()

    print("\n--- Simulation Complete ---")

if __name__ == "__main__":
    main()
