import os
from dotenv import load_dotenv
from typing import cast
import chainlit as cl

from agents import (
    Agent,
    Runner,
    AsyncOpenAI,
    OpenAIChatCompletionsModel,
    OpenAIProvider
)
from agents.run import RunConfig

load_dotenv(override=True)

gemini_api_key = os.getenv("GEMINI_API_KEY")

if not gemini_api_key:
    raise ValueError("GEMINI_API_KEY is not set. Please add it in .env file.")

@cl.on_chat_start
async def start():

    external_client = AsyncOpenAI(
        api_key=gemini_api_key,
        base_url="https://generativelanguage.googleapis.com/v1beta/openai/"
    )

    # Model Setup
    model_instance = OpenAIChatCompletionsModel(
        model="gemini-flash-latest",
        openai_client=external_client
    )

    # Provider Setup
    provider_instance = OpenAIProvider(
        openai_client=external_client
    )

    # Run Configuration
    config = RunConfig(
        model=model_instance,
        model_provider=provider_instance,
        tracing_disabled=True
    )

    # Session Memory Setup
    cl.user_session.set("chat_history", [])
    cl.user_session.set("config", config)

    # Create Agent
    agent = Agent(
        name="Assistant",
        instructions="You are a helpful AI assistant.",
        model=model_instance
    )

    cl.user_session.set("agent", agent)

    # Welcome Message
    await cl.Message(
        content="Welcome to Afsah AI Assistant! How can I help you today?"
    ).send()


@cl.on_message
async def main(message: cl.Message):

    msg = cl.Message(content="Thinking...")
    await msg.send()


    agent = cast(Agent, cl.user_session.get("agent"))
    config = cast(RunConfig, cl.user_session.get("config"))
    history = cl.user_session.get("chat_history") or []

    history.append({"role": "user", "content": message.content})

    try:
        print("\n[CALLING_AGENT_WITH_CONTEXT]\n", history, "\n")

        result = await Runner.run(
            starting_agent=agent,
            input=history,
            run_config=config
        )

        # Get response
        response = result.final_output
        msg.content = response
        await msg.update()

        # Save updated memory
        cl.user_session.set("chat_history", result.to_input_list())

        # Logs
        print(f"User: {message.content}")
        print(f"Assistant: {response}")

    except Exception as e:
        msg.content = f"Error: {str(e)}"
        await msg.update()
        print(f"Error: {str(e)}")