import logging
import json
from livekit.agents import JobContext, WorkerOptions, cli, llm
from livekit.plugins import ollama, silero, whisper 

def load_bank_context():
    try:
        with open('data/processed/chunks.json', 'r', encoding='utf-8') as f:
            data = json.load(f)
            return "\n".join([f"Բանկ: {item['bank']}, Տեղեկություն: {item['info']}" for item in data])
    except FileNotFoundError:
        return "Տվյալներ չկան:"

BANK_CONTEXT = load_bank_context()

SYSTEM_PROMPT = f"""
Դուք բանկային Voice AI եք: Խոսեք ԳՐԱԿԱՆ ՀԱՅԵՐԵՆՈՎ:
Պատասխանը սկսեք 'Հարգելի՛ հաճախորդ':
Պատասխանեք միայն Վարկերի, Ավանդների և Մասնաճյուղերի մասին:
ՏՎՅԱԼՆԵՐ: {BANK_CONTEXT}
"""

async def entrypoint(ctx: JobContext):
    await ctx.connect()

    # Տեղային LLM (Ollama)
    agent = llm.LLMAgent(
        model=ollama.ChatOllama(model="llama3"),
        system_prompt=SYSTEM_PROMPT,
    )

    # Տեղային STT
    stt = whisper.STT() 

    # Տեղային TTS 
    tts = silero.TTS()

    logging.info("Տեղային գործակալը միացված է (Առանց API բանալիների):")

if __name__ == "__main__":
    cli.run_app(WorkerOptions(entrypoint_fnc=entrypoint))