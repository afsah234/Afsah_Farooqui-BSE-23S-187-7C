import chainlit as cl

@cl.on_chat_start
async def start():
    
    cl.user_session.set("history", [])

    await cl.Message(
        content="Hello! I am Afsah Farooqui's AI Chatbot.\nWhat is your name?"
    ).send()


@cl.on_message
async def main(message: cl.Message):
   
    history = cl.user_session.get("history")

    if history is None:
        history = []

    history.append(message.content)
    cl.user_session.set("history", history)


    if len(history) == 1:
        response = (
            f"Nice to meet you, {message.content}!\n"
            f"This chatbot was developed by Afsah Farooqui."
        )

 
    else:
        response = (
            f"You said: {message.content}\n\n"
            f"I still remember your name is {history[0]}.\n"
            f"Chatbot Developed by: Afsah Farooqui"
        )

    await cl.Message(content=response).send()