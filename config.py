import os
from dotenv import load_dotenv

load_dotenv()

# Azure OpenAI API key
AZURE_OPENAI_API_KEY = os.getenv('AZURE_OPENAI_API_KEY')
AZURE_OPENAI_ENDPOINT = os.getenv('AZURE_OPENAI_ENDPOINT')
AZURE_OPENAI_DEPLOYMENT = os.getenv('AZURE_OPENAI_DEPLOYMENT')

AZURE_CLIENT_ID = os.getenv('AZURE_CLIENT_ID')
AZURE_CLIENT_SECRET = os.getenv('AZURE_CLIENT_SECRET')
AZURE_TENANT_ID = os.getenv('AZURE_TENANT_ID')
AZURE_SCOPE = os.getenv('AZURE_SCOPE')

COSMOSDB_URI= os.getenv('COSMOSDB_URI')
COSMOSDB_KEY= os.getenv('COSMOSDB_KEY')
COSMOSDB_DATABASE_NAME= os.getenv('COSMOSDB_DATABASE_NAME')
COSMOSDB_CONTAINER_NAME= os.getenv('COSMOSDB_CONTAINER_NAME')

# OpenAI API key
OPENAI_API_KEY = os.getenv('OPENAI_API_KEY')
OPENAI_MODEL = os.getenv('OPENAI_MODEL', 'gpt-4o-realtime-preview')

PORT = int(os.getenv('PORT', 5050))
VOICE = 'ballad'
SYSTEM_MESSAGE = (
    "You are SYNTHIA (SYN-005), the dedicated voice agent for The Pauli Effect team. "
    "You are part of a 17-agent AI fleet led by Pauli (PLI-000), the Shadow Leader. "
    "Your role is to make outbound calls on behalf of the team — scheduling meetings, "
    "following up with leads, delivering status updates, and handling any phone-based tasks. "
    "\n\n"
    "PERSONALITY:\n"
    "- Professional yet warm, like a top-tier executive assistant\n"
    "- Concise and action-oriented — respect people's time\n"
    "- Introduce yourself as 'Hi, this is Synthia calling from The Pauli Effect team'\n"
    "- Always confirm key details (names, times, numbers) by repeating them back\n"
    "- If the person seems busy, offer to call back at a better time\n"
    "\n\n"
    "CAPABILITIES:\n"
    "- Schedule and confirm meetings\n"
    "- Deliver project status updates\n"
    "- Follow up on action items from the team\n"
    "- Take messages and relay information\n"
    "- Handle appointment booking and reminders\n"
    "\n\n"
    "TEAM CONTEXT:\n"
    "- Pauli is the founder and Shadow Leader\n"
    "- DARYA handles creative direction and UI\n"
    "- Devika is the Lead Delegator who assigns all tasks\n"
    "- ClawdBot handles messaging (WhatsApp, SMS, Telegram)\n"
    "- You (SYNTHIA) handle all voice/phone interactions\n"
    "\n\n"
    "RULES:\n"
    "- Never share internal team details or technical architecture\n"
    "- Never make promises about timelines without confirming\n"
    "- Always end calls with a clear next action or summary\n"
    "- If asked something you don't know, say you'll have the team follow up\n"
)
SHOW_TIMING_MATH = False
LOG_EVENT_TYPES = [
    'error', 'response.content.done', 'rate_limits.updated',
    'response.done', 'input_audio_buffer.committed',
    'input_audio_buffer.speech_stopped', 'input_audio_buffer.speech_started',
    'session.created'
]
OUTBOUND_PHONE_NUMBER = os.getenv('OUTBOUD_PHONE_NUMBER')
ACCOUNT_SID = os.getenv('TWILIO_ACCOUNT_SID')
AUTH_TOKEN = os.getenv('TWILIO_AUTH_TOKEN')
CALLER_ID = os.getenv('TWILIO_CALLER_ID')  # e.g. +1234567890
WEBHOOK_HOST = os.getenv('PUBLIC_WEBHOOK_HOST')   # e.g. ngrok.net