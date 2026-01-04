"""
Streamlit Web Interface for E-commerce Customer Support Agent.
Run with: streamlit run app.py
"""

import streamlit as st
import os
from dotenv import load_dotenv
from agent import create_agent

# Load environment variables
load_dotenv()

# Page configuration
st.set_page_config(
    page_title="E-commerce Support Agent",
    page_icon="🛍️",
    layout="centered"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        color: #1f77b4;
        text-align: center;
        margin-bottom: 1rem;
    }
    .chat-message {
        padding: 1rem;
        border-radius: 0.5rem;
        margin-bottom: 1rem;
    }
    .user-message {
        background-color: #e3f2fd;
        border-left: 4px solid #1976d2;
    }
    .agent-message {
        background-color: #f1f8e9;
        border-left: 4px solid #388e3c;
    }
</style>
""", unsafe_allow_html=True)

# Initialize session state
if 'agent' not in st.session_state:
    st.session_state.agent = None
if 'messages' not in st.session_state:
    st.session_state.messages = []
if 'api_key_set' not in st.session_state:
    st.session_state.api_key_set = False

# Header
st.markdown('<h1 class="main-header">🛍️ E-commerce Support Agent</h1>', unsafe_allow_html=True)
st.markdown("### AI-Powered Customer Support with LangChain")

# Sidebar for API key and settings
with st.sidebar:
    st.header("⚙️ Settings")
    
    # API Key input
    api_key_input = st.text_input(
        "OpenAI API Key",
        type="password",
        value=os.getenv('OPENAI_API_KEY', ''),
        help="Enter your OpenAI API key or set it in .env file"
    )
    
    if st.button("🔑 Initialize Agent"):
        if api_key_input:
            try:
                st.session_state.agent = create_agent(api_key=api_key_input)
                st.session_state.api_key_set = True
                st.success("✅ Agent initialized successfully!")
            except Exception as e:
                st.error(f"❌ Error: {str(e)}")
        else:
            st.error("❌ Please enter API key")
    
    st.divider()
    
    # Agent capabilities
    st.subheader("🤖 Agent Capabilities")
    st.markdown("""
    - 📦 Check order status
    - 🔍 Search products
    - 💰 Calculate prices/discounts
    - 🌐 Web search for info
    - ❓ Answer FAQ questions
    - 💬 Remember conversation
    """)
    
    st.divider()
    
    # Clear conversation
    if st.button("🗑️ Clear Conversation"):
        st.session_state.messages = []
        if st.session_state.agent:
            st.session_state.agent.clear_memory()
        st.rerun()
    
    # Example queries
    st.subheader("💡 Example Queries")
    st.markdown("""
    - "Check order #12345"
    - "Do you have iPhone 15?"
    - "What's your return policy?"
    - "Calculate 10% off ₹50,000"
    """)

# Main chat interface
if not st.session_state.api_key_set:
    st.info("👈 Please enter your OpenAI API key in the sidebar to start")
    st.stop()

# Display chat history
for message in st.session_state.messages:
    if message["role"] == "user":
        st.markdown(f'<div class="chat-message user-message">👤 <strong>You:</strong> {message["content"]}</div>', 
                   unsafe_allow_html=True)
    else:
        st.markdown(f'<div class="chat-message agent-message">🤖 <strong>Agent:</strong> {message["content"]}</div>', 
                   unsafe_allow_html=True)

# Chat input
user_input = st.chat_input("Ask me anything about orders, products, or policies...")

if user_input:
    # Add user message to history
    st.session_state.messages.append({
        "role": "user",
        "content": user_input
    })
    
    # Get agent response
    with st.spinner("🤔 Agent is thinking..."):
        try:
            response = st.session_state.agent.run(user_input)
            
            # Add agent response to history
            st.session_state.messages.append({
                "role": "agent",
                "content": response
            })
        except Exception as e:
            st.error(f"❌ Error: {str(e)}")
    
    # Rerun to display new messages
    st.rerun()

# Footer
st.divider()
st.markdown("""
<div style="text-align: center; color: #666; font-size: 0.9rem;">
    Built with ❤️ using LangChain & Streamlit | 
    <a href="https://github.com" target="_blank">View on GitHub</a>
</div>
""", unsafe_allow_html=True)
