Armenian Voice AI Support Agent for Banks
Overview
This project is an end-to-end Voice AI customer support agent designed specifically for Armenian banks. Built using the open-source LiveKit framework , the agent provides real-time voice assistance in Armenian. It is strictly restricted to three topics: Credits, Deposits, and Branch Locations.

Architecture & Design Decisions
To ensure scalability and high performance, the following architecture was chosen:


Framework: LiveKit (Open Source) was used instead of LiveKit Cloud to meet the project's core requirement.


Data Strategy (RAG): We use a Retrieval-Augmented Generation (RAG) approach. Data is scraped from official bank websites (Ameriabank, VTB, Fast Bank), processed into chunks, and stored in chunks.json.


LLM (Large Language Model): GPT-4o was selected for its superior understanding of the Armenian language and ability to follow strict guardrails.


STT (Speech-to-Text): Deepgram (Nova-2) was chosen for its low latency and high accuracy in Armenian speech recognition.


TTS (Text-to-Speech): ElevenLabs provides the most natural-sounding "Literary Armenian" (Գրական հայերեն) voice.

Project Structure
Based on the implementation:


scrape_banks.py: Scrapes data from official bank websites.


preprocess.py: Cleans and categorizes raw data into Credits, Deposits, and Branches.


voice_model.py: The main logic for the AI agent, including guardrails and prompt engineering.


livekit_server/: Contains configurations for the self-hosted LiveKit server.

Setup Instructions
1. Prerequisites
Python 3.10+

LiveKit Server (installed locally via curl -sSL https://get.livekit.io | bash)

2. Installation
Clone the repository and install dependencies:

Bash
pip install -r requirements.txt
3. Data Preparation
Run the scraper and preprocessor to generate the knowledge base:

Bash
python scripts/scrape_banks.py
python scripts/preprocess.py
4. Running the Server
In a separate terminal, start the local LiveKit server:

Bash
livekit-server --dev
5. Running the Agent
Start the Voice AI agent:

Bash
python models/voice_model.py dev
Guardrails & Evaluation

Topic Restriction: The agent is programmed to refuse any questions not related to Credits, Deposits, or Branch Locations.


Data Integrity: The model strictly relies on ingested website data and does not use outside knowledge.

Professional Tone: Every response starts with "Հարգելի՛ հաճախորդ" (Dear Customer) and uses formal Armenian.