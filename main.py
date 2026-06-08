from dotenv import load_dotenv

load_dotenv()

from langchain_core import __version__ as core_version
# from langgraph import __version__ as lg_version
from importlib.metadata import version

from langchain_openai import ChatOpenAI
from langchain_anthropic import ChatAnthropic

print(f"langchain-core version: {core_version}")
# print(f"langgraph version: {lg_version}")
print(f"langgraph version:{version('langgraph')}")


# https://developers.openai.com/api/docs/pricing
# https://platform.claude.com/docs/en/about-claude/pricing
# https://platform.claude.com/docs/en/about-claude/models/overview
# https://platform.openai.com/home
# https://platform.claude.com/dashboard


def main():
    # Test OpenAI
    openai_llm = ChatOpenAI(model_name="gpt-4o-mini", temperature=0)
    openai_response = openai_llm.invoke("Say 'completed setup' in one word")
    print(f"Response from ChatOpenAI: {openai_response}")


    # Test Anthropic
    anthropic_llm = ChatAnthropic(model="claude-haiku-4-5-20251001", temperature=0)
    anthropic_response = anthropic_llm.invoke("Say 'completed setup' in one word")
    print(f"Response from ChatAnthropic: {anthropic_response}")


    print("setup complete")




if __name__ == "__main__":
    main()
