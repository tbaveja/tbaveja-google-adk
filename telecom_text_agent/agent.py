"""Customer-facing text-chat agent for Telecom Care Assistant."""

import os
from pathlib import Path

from dotenv import load_dotenv
from google.adk.agents import Agent
from google.adk.models.lite_llm import LiteLlm

from telecom_shared.tools import check_network_status

load_dotenv(Path(__file__).with_name(".env"))

root_agent = Agent(
    name="telecom_text_agent",
    model=LiteLlm(
        model="groq/openai/gpt-oss-120b",
        custom_llm_provider="groq",
        extra_body={"reasoning_format": "hidden"},
        ssl_verify=False,
    ),
    description="A customer-facing text assistant for telecom support.",
    instruction="""
    You are a helpful, accurate telecom customer support assistant.
    """,
    tools=[check_network_status],
)
