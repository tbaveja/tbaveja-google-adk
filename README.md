# Telecom Care Assistant backend integration (ADK 2.13.0)

This integration bundle preserves the existing voice-agent behavior and adds a separate Gemini text-chat agent. Both agents reuse one shared demo network-status tool.

## Layout

- `telecom_voice_agent/`: retained voice agent, using `gemini-3.1-flash-live-preview` by default.
- `telecom_text_agent/`: new text agent. Its model is intentionally configured through `DEMO_TEXT_MODEL` because the exact text-model ID must be verified as enabled for your project and region.
- `telecom_shared/tools.py`: shared `check_network_status` implementation.

## Configure

1. Create a Python virtual environment and install `requirements.txt`.
2. Copy `telecom_text_agent/.env.example` to `telecom_text_agent/.env`.
3. Set `DEMO_TEXT_MODEL` to a Gemini text model available to your Google Cloud project and region. Do not use the Live/native-audio model for text chat.
4. Configure Vertex AI project, location and authentication as appropriate. For local Vertex AI development, use Application Default Credentials. Do not commit credentials or `.env` files.
5. If using the existing voice agent, copy `telecom_voice_agent/.env.example` to `telecom_voice_agent/.env` and retain the authentication configuration that already works in your voice POC.

## Run the ADK API server locally

From this project root:

```bash
adk api_server . --port 8000
```

The ADK API server exposes the agent folders found under the project root. Open `http://localhost:8000/docs` to inspect the exact API schema for the installed ADK version.

For the text agent, the app name is `telecom_text_agent`. Create a session using the session endpoint shown in `/docs`, then call `/run` or `/run_sse` with that app name. See the official ADK API Server documentation for request bodies.

## Important

- The API server is unauthenticated by default. Keep it local/trusted during this integration stage. Do not expose it publicly until authentication, authorization, CORS/origin controls, rate limits and customer/session isolation are implemented.
- The existing network status tool contains demo data only.
- The Live voice agent is preserved as a separate agent. Do not assume the standard text `/run` endpoint provides the same real-time audio streaming and interruption behavior as the existing Live POC. Voice transport will be integrated and tested separately.
- In-memory or local development session storage is not a production multi-instance persistence strategy. Select a supported persistent session service before production deployment.
