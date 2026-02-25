🚀 Monday.com BI Agent
An AI-powered Business Intelligence (BI) agent designed to transform raw project data into executive-level insights. This tool integrates directly with Monday.com and uses Groq's LPU Inference Engine to analyze sales pipelines and work orders in real-time.

✨ Key Features
Real-time Integration: Dynamically fetches data from Monday.com Boards (Deals & Work Orders) via GraphQL.

Agentic Intelligence: Powered by llama-3.3-70b-versatile on Groq for sub-second, high-reasoning responses.

Interactive Dashboard: Built with Streamlit to provide a user-friendly chat interface for non-technical stakeholders.

Data Resilience: Custom normalization layer to handle "messy" data, null values, and complex GraphQL structures.

🛠️ Tech Stack
Frontend: Streamlit

AI Engine: Groq (Llama 3.3)

API: Monday.com GraphQL API v2

Backend: Python (Requests, Httpx, Dotenv)

🚀 Quick Start
1. Prerequisites
Python 3.9+

A Monday.com API Token

A Groq API Key

2. Setup
Clone the repository and install dependencies:

Bash

git clone https://github.com/ThanmayaAnoop/monday-bi-agent.git
cd monday-bi-agent
pip install -r requirements.txt
3. Configuration
Create a .env file in the root directory and add your credentials:

Plaintext

MONDAY_API_TOKEN=your_monday_token
GROQ_API_KEY=your_groq_key
DEALS_BOARD_ID=your_deals_board_id
WORK_ORDERS_BOARD_ID=your_work_orders_id
4. Run the Application
Bash

streamlit run main.py
🧠 Decision Log
A detailed 2-page Decision Log is included in this repository. It documents the technical hurdles cleared during development, including:

The pivot from Gemini to Groq for better rate-limit management.

Bypassing SSL certificate verification for restricted local environments.

Handling memory allocation issues on Windows environments (OpenBLAS).

📄 License
Distributed under the MIT License. See LICENSE for more information.
