
import os
from openai import AsyncOpenAI
from agents import set_default_openai_client, OpenAIChatCompletionsModel, Agent,set_tracing_disabled
from tools import read_user_profile, update_user_profile

# 1. Load API Key from environment variables
GEMINI_API_KEY = os.getenv("GEMINI_API_KEY")

if not GEMINI_API_KEY:
    raise ValueError("GEMINI_API_KEY environment variable not set.")

# 2. Define the custom base URL for Gemini
GEMINI_BASE_URL = "https://generativelanguage.googleapis.com/v1beta/openai/"

# 3. Create a custom AsyncOpenAI client instance with the Gemini base URL and API key
custom_openai_client = AsyncOpenAI(
    base_url=GEMINI_BASE_URL,
    api_key=GEMINI_API_KEY,
)

# 4. Set this custom client as the default for the openai-agents SDK
set_default_openai_client(custom_openai_client)
set_tracing_disabled(True)

# 5. Initialize OpenAIChatCompletionsModel for Gemini
gemini_model = OpenAIChatCompletionsModel(model="gemini-2.0-flash",openai_client=custom_openai_client)

# 6. Initialize the Agent and bind tools
agent = Agent(
    name="Personal Assistant",
    model=gemini_model,
    tools=[read_user_profile, update_user_profile],
    instructions= "Greet users by name if known. Detect when users share personal info and save it using tools.")