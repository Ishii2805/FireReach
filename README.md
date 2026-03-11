# FireReach - Autonomous Outreach Engine

A simple Python prototype for an AI agent that automates outreach research and email generation. It acts as a multi-tool autonomous engine that coordinates a data harvester, an analyst, and an email sender sequence.

## Overview

The application is built using:
- **FastAPI** for a lightweight backend API and HTML UI serving.
- **Python / Google Gemini** for intelligent text generation and data synthesis.

## Agent Workflow

The FireReach agent sequentially runs three explicit tools:

1. **Signal Harvester**: Takes a company name and mocks realistic signals (funding, hiring, etc.).
2. **Research Analyst**: Takes the signals and Ideal Customer Profile (ICP), and generates an executive account brief via LLM.
3. **Outreach Sender**: Uses the ICP, signals, and account brief to generate a highly personalized cold email, and mocks sending it.

## How to Run the Project

### Prerequisites
- Python 3.8+
- Google Gemini API Key

### Step-by-Step

1. **Install Dependencies**
   Navigate to the project folder, then run:
   ```bash
   pip install -r requirements.txt
   ```

2. **Set your API Key**
   The project uses `dotenv`. Place your API key in the `.env` file (copy it to `.env` if you used `.env.example`):
   ```ini
   GEMINI_API_KEY=your_actual_api_key_here
   ```

3. **Start the Application**
   Run the following command to start the FastAPI server:
   ```bash
   python main.py
   ```
   *Note: This runs Uvicorn internally on port 8000.*

4. **Access the App**
   Open your browser to: [http://localhost:8000](http://localhost:8000)
   Fill out the form to invoke the AI agent. Watch the terminal logs for intermediate outputs!
