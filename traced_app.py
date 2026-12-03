import os
from dotenv import load_dotenv
from langchain_anthropic import ChatAnthropic

# Load environment variables
load_dotenv()

# Check API keys
if not os.getenv("ANTHROPIC_API_KEY"):
    raise ValueError("Anthropic API key is missing!")

if not os.getenv("LANGSMITH_API_KEY"):
    raise ValueError("LangSmith API key is missing!")

# Enable LangSmith tracing
os.environ["LANGSMITH_TRACING"] = "true"
os.environ["LANGSMITH_PROJECT"] = "caie-week2"

# Connect to Claude
llm = ChatAnthropic(
    model="claude-haiku-5-5"
)

# Ask Claude
response = llm.invoke(
    "Explain LangChain in simple English in two sentences."
)

print("\nClaude response:")
print(response.content)

print("\nProgram completed!")