# 🛍️ E-commerce Customer Support Agent

AI-powered customer support agent built with **LangChain** and **Streamlit**. Uses GPT-4o-mini for intelligent conversation and tool usage.

## ✨ Features

- **🤖 ReAct Agent Pattern**: Reasoning + Acting with LangChain
- **🔧 5 Specialized Tools**:
  - 📦 Order status tracking
  - 🔍 Product search
  - 💰 Calculator for discounts/prices
  - 🌐 Web search (DuckDuckGo)
  - ❓ FAQ database
- **💬 Conversation Memory**: Multi-turn conversations
- **🌐 Web Interface**: Beautiful Streamlit UI
- **💸 Cost-Effective**: Uses GPT-4o-mini (~₹0.15 per query)

## 📋 Prerequisites

- Python 3.10 or 3.11
- OpenAI API key
- Git (for version control)

## 🚀 Quick Start

### 1. Clone Repository

```bash
git clone <your-repo-url>
cd ecommerce_agent_project
```

### 2. Create Virtual Environment

**Windows:**
```bash
python -m venv venv
venv\Scripts\activate
```

**Mac/Linux:**
```bash
python3 -m venv venv
source venv/bin/activate
```

### 3. Install Dependencies

```bash
pip install -r requirements.txt
```

### 4. Setup Environment Variables

Create `.env` file from template:

```bash
cp .env.example .env
```

Edit `.env` and add your OpenAI API key:

```
OPENAI_API_KEY=sk-your-actual-api-key-here
```

### 5. Run the Application

**Option A: Web Interface (Streamlit)**

```bash
streamlit run app.py
```

Opens browser at: `http://localhost:8501`

**Option B: Command Line (Python)**

```bash
python agent.py
```

## 📁 Project Structure

```
ecommerce_agent_project/
├── venv/                 # Virtual environment (create yourself)
├── __pycache__/         # Python cache (auto-generated)
├── .env                 # Your API keys (create from .env.example)
├── .env.example         # Environment template
├── requirements.txt     # Python dependencies
├── mock_data.py        # Mock databases (orders, products, FAQ)
├── tools.py            # Tool functions (calculator, search, etc.)
├── agent.py            # LangChain agent logic
├── app.py              # Streamlit web interface
├── README.md           # This file
└── DEMO_SCRIPT.md      # Teaching demo script
```

## 🛠️ Usage Examples

### Web Interface

1. Start app: `streamlit run app.py`
2. Enter API key in sidebar
3. Click "Initialize Agent"
4. Start chatting!

**Example queries:**
- "Check order #12345"
- "Do you have iPhone 15 in stock?"
- "What's your return policy?"
- "Calculate 10% discount on ₹50,000"

### Python Code

```python
from agent import create_agent

# Create agent
agent = create_agent(api_key="sk-your-key")

# Single query
response = agent.run("What's the status of order #12345?")
print(response)

# Multi-turn conversation (with memory)
agent.run("Show me laptops")
agent.run("What's the price?")  # Remembers context!

# Clear memory
agent.clear_memory()
```

## 🔧 Customization

### Add New Tools

Edit `tools.py`:

```python
def my_custom_tool(param: str) -> str:
    """Tool description for GPT."""
    # Your logic here
    return result
```

Edit `agent.py` to register tool:

```python
Tool(
    name="my_tool",
    func=my_custom_tool,
    description="When to use this tool..."
)
```

### Change LLM Model

Edit `.env`:

```
LLM_MODEL=gpt-4o  # More powerful, more expensive
```

Or in code:

```python
agent = EcommerceAgent(model="gpt-4o")
```

### Modify Mock Data

Edit `mock_data.py`:
- `ORDERS_DB`: Add/modify orders
- `PRODUCTS_DB`: Add/modify products
- `FAQ_DB`: Add/modify FAQs

## 💰 Cost Estimation

Using **GPT-4o-mini**:
- ~₹0.15 per query (with tools)
- 100 queries/day = ₹15/day
- 1000 queries/month = ₹150/month

**Cost-saving tips:**
- Use GPT-4o-mini (default)
- Limit `max_iterations` in agent
- Cache frequent queries

## 🐛 Troubleshooting

### "OpenAI API key not found"
- Check `.env` file exists
- Verify API key is correct
- Make sure `.env` is in project root

### "Module not found"
- Activate virtual environment: `venv\Scripts\activate` (Windows) or `source venv/bin/activate` (Mac/Linux)
- Install dependencies: `pip install -r requirements.txt`

### "DuckDuckGo search failed"
- Check internet connection
- DuckDuckGo might be rate-limiting (wait 1 min)
- Try different search query

### Agent gives wrong answers
- Check verbose output in terminal
- Verify tool functions work correctly
- Ensure mock data is correct

## 📚 Learning Resources

- **LangChain Docs**: https://python.langchain.com/
- **Streamlit Docs**: https://docs.streamlit.io/
- **OpenAI API**: https://platform.openai.com/docs

## 🤝 Contributing

1. Fork the repository
2. Create feature branch: `git checkout -b feature-name`
3. Commit changes: `git commit -m 'Add feature'`
4. Push to branch: `git push origin feature-name`
5. Submit pull request

## 📄 License

MIT License - feel free to use for learning and commercial projects.

## 👨‍💻 Author

Created for AI Agent Bootcamp - January 2026

---

**Built with ❤️ using LangChain & Streamlit**
