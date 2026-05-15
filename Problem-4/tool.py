from agents import Agent, Runner
from main import config

print("Starting Afsah Tool Agent...")

agent = Agent(
    name="Afsah History Assistant",
    instructions=(
        "You are a helpful assistant. "
        "Answer in 2-3 short lines. "
        "First give correct answer, then add one interesting historical fact."
    )
)

try:
    result = Runner.run_sync(
        agent,
        "Who founded Pakistan?",
        run_config=config
    )

    print("\n Response:\n")
    print(result.final_output)

except Exception as e:
    print(" Error occurred:", str(e))