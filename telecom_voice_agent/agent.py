"""Existing Telecom Care voice agent, retained with its shared tool extracted."""

import os
from pathlib import Path

from dotenv import load_dotenv
from google.adk.agents import Agent
from google.adk.models import Gemini

from telecom_shared.tools import check_network_status

# Load configuration from this agent's own directory, not a hard-coded cwd path.
# override=True so a Vertex flag loaded for another agent in this process
# cannot replace this agent's API-key settings.
load_dotenv(Path(__file__).with_name(".env"), override=True)

VOICE_MODEL = os.getenv(
    "DEMO_AGENT_MODEL",
    "gemini-3.1-flash-live-preview",
)

_api_key = os.getenv("GOOGLE_API_KEY") or os.getenv("GEMINI_API_KEY")
if not _api_key:
    raise RuntimeError(
        "telecom_voice_agent requires GOOGLE_API_KEY in telecom_voice_agent/.env"
    )

root_agent = Agent(
    name="telecom_voice_agent",
    model=Gemini(
        model=VOICE_MODEL,
        # Stay on the Gemini Developer API. Vertex mode ignores GOOGLE_API_KEY
        # when GOOGLE_CLOUD_PROJECT is set and then requires ADC.
        client_kwargs={"vertexai": False, "api_key": _api_key},
    ),
    description="A real-time telecom customer support voice assistant.",
    instruction="""
    You are a fast, friendly telecom voice assistant.
    """,
    tools=[check_network_status],
)
