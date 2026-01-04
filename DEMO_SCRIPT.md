# 🎬 Demo Script: E-commerce Agent

**Duration:** 20 minutes  
**Audience:** Students learning LangChain  
**Goal:** Show agent capabilities and LangChain concepts

---

## 📋 Pre-Demo Checklist

- [ ] Virtual environment activated
- [ ] Dependencies installed (`pip install -r requirements.txt`)
- [ ] `.env` file created with valid API key
- [ ] Terminal ready to show verbose output
- [ ] Browser ready for Streamlit

---

## 🎯 Demo Flow

### Part 1: Introduction (2 min)

**Script:**
> "Today we're running the e-commerce agent we built with LangChain. 
> This agent can:
> - Check orders
> - Search products
> - Answer FAQs
> - Calculate prices
> - Search the web
>
> All using LangChain's ReAct pattern with just 20 lines of code!"

---

### Part 2: Command Line Demo (8 min)

#### Step 1: Show Project Structure

```bash
ls
```

**Script:**
> "Our project has:
> - `mock_data.py` - Databases (orders, products, FAQs)
> - `tools.py` - 5 tool functions
> - `agent.py` - LangChain agent (the brain)
> - `app.py` - Streamlit web interface
> - `requirements.txt` - Dependencies"

#### Step 2: Run Agent in Terminal

```bash
python agent.py
```

**Script:**
> "Let's test the agent with some queries..."

**Watch the output - point out:**
- "See the THOUGHT? Agent is reasoning!"
- "ACTION: order_status - Agent chose the right tool!"
- "OBSERVATION: Here's the tool result"
- "FINAL ANSWER: Agent formatted it nicely!"

**Key Moment:**
> "This is the ReAct pattern we learned on Saturday! 
> But instead of 200 lines, LangChain does it automatically!"

---

### Part 3: Streamlit Web Demo (8 min)

#### Step 1: Start Streamlit

```bash
streamlit run app.py
```

**Script:**
> "Now let's see it as a web app..."

#### Step 2: Initialize Agent

1. Show sidebar
2. Paste API key
3. Click "Initialize Agent"

**Script:**
> "Behind the scenes, this created our LangChain agent with all 5 tools."

#### Step 3: Demo Queries

**Query 1: Order Status** (Simple tool use)
```
What's the status of order #12345?
```

**Script:**
> "Watch the agent: 
> - Thinks: 'I need order_status tool'
> - Uses tool
> - Formats response
> All automatic!"

**Query 2: Product Search** (Different tool)
```
Do you have iPhone 15 in stock?
```

**Script:**
> "Different query → different tool!
> Agent chose product_search automatically.
> LangChain handles the tool selection!"

**Query 3: Multi-turn with Memory**
```
Show me laptops
```
*Wait for response, then:*
```
What's the price?
```

**Script:**
> "Notice: I didn't say 'laptop price' - just 'the price'
> Agent REMEMBERED we were talking about laptops!
> That's ConversationBufferMemory in action!"

**Query 4: Complex Multi-Tool**
```
Calculate 10% discount on iPhone 15 Pro and check if it's in stock
```

**Script:**
> "This needs TWO tools:
> 1. product_search - find price
> 2. calculator - compute discount
>
> Watch agent chain them together automatically!
> This is the power of ReAct + LangChain!"

**Query 5: Web Search**
```
What are the latest reviews of MacBook Pro 14-inch?
```

**Script:**
> "Agent doesn't know reviews - they're not in our database.
> So it uses web_search tool to find current information!
> DuckDuckGo integration via LangChain!"

---

### Part 4: Code Walkthrough (5 min)

#### Open `agent.py` in VS Code

**Point out key sections:**

**1. Tool Creation (Line ~50)**
```python
Tool(
    name="order_status",
    func=order_status_tool,
    description="Check order status..."
)
```

**Script:**
> "This is how we wrap functions as LangChain tools.
> Saturday: 50 lines of parsing
> Sunday: 5 lines with Tool()
> Same functionality!"

**2. Agent Creation (Line ~70)**
```python
agent = create_react_agent(
    llm=self.llm,
    tools=self.tools,
    prompt=self.prompt
)
```

**Script:**
> "ONE line creates the entire ReAct agent!
> Saturday: We coded the loop manually
> Sunday: create_react_agent() does it all!"

**3. Memory Addition (Line ~75)**
```python
memory = ConversationBufferMemory()
agent_executor = AgentExecutor(
    agent=agent,
    tools=tools,
    memory=memory  # ← One parameter!
)
```

**Script:**
> "Saturday: 30 lines of memory management
> Sunday: ONE parameter adds memory!
> This is why we use frameworks!"

---

### Part 5: Comparison Slide (2 min)

**Show on screen:**

```
SATURDAY (From Scratch):
✓ Learned how agents work
✓ Built ReAct loop manually
✓ 200+ lines of code
✓ Deep understanding

SUNDAY (LangChain):
✓ Same functionality
✓ 20 lines of code
✓ Production-ready
✓ Industry standard

Result: Best of both worlds!
```

**Script:**
> "Saturday gave you understanding.
> Sunday gives you efficiency.
> Together: You're production-ready!"

---

## ❓ Q&A Preparation

### Expected Questions:

**Q: "Does LangChain cost less than custom code?"**
A: "No - same API calls, same cost. But development time is 10x faster!"

**Q: "Can we customize the tools?"**
A: "YES! Just edit tools.py and register in agent.py. Super flexible!"

**Q: "What if we want to use a different LLM?"**
A: "Change one line: `ChatOpenAI(model='gpt-4o')` or use Claude, Gemini, etc."

**Q: "How do we deploy this?"**
A: "Multiple options:
- Streamlit Cloud (free)
- AWS/Azure/GCP
- Docker container
We'll cover deployment next!"

---

## 🎯 Key Takeaways to Emphasize

1. **LangChain = Professional Tool**
   - Industry standard
   - Battle-tested
   - Active community

2. **Same Agent, Less Code**
   - Saturday: 200 lines
   - Sunday: 20 lines
   - Same functionality

3. **Understanding is Critical**
   - Without Saturday, this is magic
   - With Saturday, this is convenience
   - You know what's happening under the hood!

4. **Production Ready**
   - Add to portfolio
   - Use in projects
   - Hire-worthy skill

---

## 📝 Post-Demo Action Items

**For Students:**
1. Clone repository
2. Run locally
3. Modify tools.py (add custom tool)
4. Deploy to Streamlit Cloud
5. Add to GitHub portfolio

**Next Session:**
- Git basics
- GitHub deployment
- Streamlit Cloud hosting
- Portfolio building

---

**Demo Complete! Questions?** 🎉
