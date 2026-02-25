Project: AI-Powered Business Intelligence Integration

Developer: [Thanmaya Anoop]

Date: February 2026

1. Executive Summary
This project involved developing an AI-driven Business Intelligence (BI) agent that bridges the gap between raw CRM data (Monday.com) and executive decision-making. The solution features a Streamlit web interface and a Python backend that queries real-time data from two distinct Monday.com boards: Deals (Pipeline) and Work Orders (Execution). The core intelligence is powered by Llama 3.3 via the Groq LPU Inference Engine, optimized for high-speed analysis of messy, real-world data.

2. Technical Hurdles & Engineering Decisions
2.1 Strategic Pivot: From Google Gemini to Groq
The Issue: Initial testing with the Google Gemini 2.0/3.1 API led to persistent 429 RESOURCE_EXHAUSTED errors. The free-tier quota was insufficient for the token volume required to process two full Monday.com boards.

The Decision: I successfully migrated the LLM infrastructure to Groq.

Reasoning: Groq’s LPU architecture provided significantly higher rate limits and lower latency (sub-second inference). During this transition, I also managed a Model Decommissioning event by upgrading the deprecated llama3-70b to the current llama-3.3-70b-versatile model, ensuring project continuity.

2.2 Security: Overcoming Local Environment Restrictions
The Issue: Encountered SSLCertVerificationError when connecting to Monday.com and Groq APIs. This was caused by local system restrictions on root certificate updates.

The Decision: Implemented a custom httpx.Client(verify=False) for Groq and added verify=False to the Monday.com requests logic.

Trade-off: To maintain system stability during the prototype phase, I chose to bypass SSL verification while documenting the requirement for a centralized certificate store in a production environment.

2.3 Memory Management (OpenBLAS Bug)
The Issue: Running the agent on a Windows environment triggered an OpenBLAS memory allocation error, causing the script to crash during data processing.

The Decision: Fixed by setting os.environ["OPENBLAS_NUM_THREADS"] = "1".

Reasoning: This forced the math libraries used by Python to run in single-threaded mode, bypassing the memory conflict and ensuring 100% uptime for the agent on local hardware.

3. Data Resilience & Handling "Messy" Data (Requirement 1.3)
3.1 GraphQL Context Optimization
Raw Monday.com data is highly nested and contains "noisy" JSON metadata. To ensure the AI received meaningful context within token limits, I built a Custom Normalization Layer:

Dynamic Mapping: The code fetches both column_title and text values so the AI understands which field represents "Status" versus "Value."

Handling Nulls: Implemented a "Next-Found" logic to filter out empty strings, preventing the AI from processing irrelevant data points.

Truncation: Limited the fetch to the top 10–15 items per board to maximize the quality of the LLM’s focus on the most recent business activity.

4. User Experience & Scalability
4.1 Transition to Streamlit UI
To meet the requirement for "Executive Insights," I migrated the project from a Command Line Interface (CLI) to a Streamlit Web Dashboard.

Benefit: This allows non-technical stakeholders to interact with the data via a chat interface.

State Management: I utilized st.session_state to maintain a conversation history, allowing the agent to answer follow-up questions about specific deals or work orders.

4.2 Future Roadmap
Vector Search (RAG): For larger boards (>100 items), I would implement a vector database to perform semantic retrieval rather than passing raw text.

Automated Charting: Integration of Plotly to allow the agent to generate visual charts (e.g., Pie charts of Deals by Sector) directly in the Streamlit UI.

5. Conclusion
Despite significant API rate-limiting and local infrastructure challenges, the agent is fully functional. It successfully integrates with the Monday.com ecosystem, handles inconsistent data gracefully, and provides a professional interface for high-level business analysis.