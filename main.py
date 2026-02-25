import streamlit as st
import os
import requests
import urllib3
import httpx
from dotenv import load_dotenv
from groq import Groq

# --- INITIAL SETUP ---
os.environ["OPENBLAS_NUM_THREADS"] = "1"
urllib3.disable_warnings(urllib3.exceptions.InsecureRequestWarning)
load_dotenv()

st.set_page_config(page_title="Monday BI Agent", page_icon="📊")
st.title("🚀 Monday.com BI Agent")

# --- CLIENTS ---
client = Groq(
    api_key=os.getenv("GROQ_API_KEY"),
    http_client=httpx.Client(verify=False)
)

MONDAY_TOKEN = os.getenv("MONDAY_API_TOKEN")
DEALS_ID = os.getenv("DEALS_BOARD_ID")
WORK_ORDERS_ID = os.getenv("WORK_ORDERS_BOARD_ID")

# --- DATA FETCHING ---
def fetch_data(board_id):
    if not board_id: return "Board ID missing"
    url = "https://api.monday.com/v2"
    headers = {"Authorization": MONDAY_TOKEN, "Content-Type": "application/json"}
    query = """
    { 
      boards (ids: %s) { 
        items_page (limit: 15) { 
          items { 
            name 
            column_values { 
              column { title }
              text 
            } 
          } 
        } 
      } 
    }
    """ % board_id
    try:
        resp = requests.post(url, json={'query': query}, headers=headers, verify=False).json()
        items = resp['data']['boards'][0]['items_page']['items']
        summary = []
        for i in items:
            cols = [f"{cv['column']['title']}: {cv['text']}" for cv in i['column_values'] if cv['text']]
            summary.append(f"**{i['name']}**: {' | '.join(cols)}")
        return "\n\n".join(summary)
    except Exception as e:
        return f"Fetch error: {e}"

# --- STREAMLIT UI ---
with st.sidebar:
    st.header("Board Status")
    if st.button("Refresh Monday.com Data"):
        st.cache_data.clear()
        st.success("Data reloaded!")

# Fetch context for the LLM
deals_context = fetch_data(DEALS_ID)
work_context = fetch_data(WORK_ORDERS_ID)

# Chat Interface
if "messages" not in st.session_state:
    st.session_state.messages = []

# Display chat history
for message in st.session_state.messages:
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

# User Input
if prompt := st.chat_input("Ask about your pipeline or work orders..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Generate AI Response
    with st.chat_message("assistant"):
        try:
            full_prompt = f"Deals Data:\n{deals_context}\n\nWork Orders:\n{work_context}\n\nQuery: {prompt}"
            completion = client.chat.completions.create(
                model="llama-3.3-70b-versatile",
                messages=[
                    {"role": "system", "content": "You are a professional BI Agent. Answer based on the data provided."},
                    {"role": "user", "content": full_prompt}
                ]
            )
            response = completion.choices[0].message.content
            st.markdown(response)
            st.session_state.messages.append({"role": "assistant", "content": response})
        except Exception as e:
            st.error(f"Error: {e}")

def ask_agent(user_query):
    # Fetch data from BOTH boards
    deals_context = fetch_data(DEALS_ID)
    work_orders_context = fetch_data(WORK_ORDERS_ID)
    
    prompt = f"""
    You are a Founder-level Business Intelligence Agent. 
    You have access to two data sources from Monday.com:
    
    DEALS BOARD (Pipeline):
    {deals_context}
    
    WORK ORDERS BOARD (Execution):
    {work_orders_context}
    
    User Question: {user_query}
    
    Instructions:
    1. If the question is about revenue or future sales, look at DEALS.
    2. If it's about project progress or current work, look at WORK ORDERS.
    3. If data is messy or missing, mention it.
    4. Provide a professional, concise executive insight.
    """
    
    try:
        # Groq uses chat.completions.create
        response = client.chat.completions.create(
        model="llama-3.3-70b-versatile",
            messages=[
                {"role": "system", "content": "You are a helpful BI assistant."},
                {"role": "user", "content": prompt}
            ],
            temperature=0.5,
            max_tokens=1024
        )
        return response.choices[0].message.content
    except Exception as e:
        if "429" in str(e):
            return "Groq Quota reached. Please wait a moment."
        return f"An error occurred with Groq: {e}"

if __name__ == "__main__":
    question = "How's our pipeline looking for the energy sector?"
    print(f"Querying Groq Agent: {question}...\n")
    print(ask_agent(question))