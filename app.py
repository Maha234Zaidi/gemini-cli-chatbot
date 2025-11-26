
# import chainlit as cl
# from agents import Runner, Agent
# from agent import agent

# @cl.on_chat_start
# async def start():
#     cl.user_session.set("agent", agent)
#     await cl.Message(
#         content="Hello, how can I assist you today?"
#     ).send()

# @cl.on_message
# async def main(message: cl.Message):
#     current_agent: Agent = cl.user_session.get("agent") 

#     # Pass the user message to the Agent and await the full response
#     response = await Runner.run(current_agent, message.content)

#     # Log tool outputs for debugging
#     if response.tool_outputs:
#         for tool_output in response.tool_outputs:
#             if tool_output.is_error:
#                 print(f"Tool Error: {tool_output.tool_name} failed with {tool_output.output}")
#             else:
#                 print(f"Tool Output: {tool_output.tool_name} returned {tool_output.output}")

#     # Send the final text response to the UI
#     await cl.Message(
#         content=response.final_output
#     ).send()


import chainlit as cl
from agents import Runner, Agent
from agent import agent

@cl.on_chat_start
async def start():
    cl.user_session.set("agent", agent)
    await cl.Message(
        content="Hello, how can I assist you today?"
    ).send()

@cl.on_message
async def main(message: cl.Message):
    current_agent: Agent = cl.user_session.get("agent") 

    # Pass the user message to the Agent and await the full response
    response = await Runner.run(current_agent, message.content)

    # Log tool outputs for debugging safely
    if hasattr(response, "tool_outputs") and response.tool_outputs:
        for tool_output in response.tool_outputs:
            if getattr(tool_output, "is_error", False):
                print(f"Tool Error: {tool_output.tool_name} failed with {tool_output.output}")
            else:
                print(f"Tool Output: {tool_output.tool_name} returned {tool_output.output}")

    # Send the final text response to the UI
    await cl.Message(
        content=response.final_output
    ).send()
