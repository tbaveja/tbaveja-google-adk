FROM python:3.11-slim

WORKDIR /app

COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt

COPY telecom_shared ./telecom_shared
COPY telecom_text_agent ./telecom_text_agent
COPY telecom_voice_agent ./telecom_voice_agent

ENV PYTHONUNBUFFERED=1
ENV PORT=8080

EXPOSE 8080

CMD ["sh", "-c", "adk web . --host 0.0.0.0 --port ${PORT:-8080}"]