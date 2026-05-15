from agents import Agent, handoff

billing_agent = Agent(
    name="Billing Agent",
    instructions="You only handle billing issues."
)

refund_agent = Agent(
    name="Refund Agent",
    instructions="You only handle refund issues."
)


custom_refund_handoff = handoff(
    agent=refund_agent,
    tool_name_override="custom_refund_tool",
    tool_description_override="Handle refund requests."
)

damage_refund_handoff = handoff(
    agent=refund_agent,
    tool_name_override="damage_refund_tool",
    tool_description_override="Handle damaged item refunds."
)

late_delivery_refund_handoff = handoff(
    agent=refund_agent,
    tool_name_override="late_delivery_refund_tool",
    tool_description_override="Handle late delivery refunds."
)


triage_agent = Agent(
    name="Triage Agent",
    instructions="Route user requests to correct agent.",
    handoffs=[
        billing_agent,
        custom_refund_handoff,
        damage_refund_handoff,
        late_delivery_refund_handoff
    ]
)


def main():
    print("Afsah: My order arrived 10 days late. I want a refund.")
    print("Afsah: Routed to Refund Agent (late delivery handler)")

if __name__ == "__main__":
    main()