# 🚀 Local Setup Instructions

## 📥 STEP 1: DOWNLOAD ALL FILES

Download the entire `ecommerce_agent_project` folder to your computer.

**Your folder should have these files:**
```
ecommerce_agent_project/
├── .env.example
├── .gitignore
├── requirements.txt
├── mock_data.py
├── tools.py
├── agent.py
├── app.py
├── README.md
└── DEMO_SCRIPT.md
```

---

## 🐍 STEP 2: CREATE VIRTUAL ENVIRONMENT

Open terminal/command prompt in the project folder.

### Windows:
```bash
python -m venv venv
venv\Scripts\activate
```

### Mac/Linux:
```bash
python3 -m venv venv
source venv/bin/activate
```

**You should see `(venv)` in your terminal prompt!**

---

## 📦 STEP 3: INSTALL DEPENDENCIES

```bash
pip install -r requirements.txt
```

**Wait ~2 minutes for installation to complete.**

---

## 🔑 STEP 4: SETUP API KEY

### Create `.env` file:

```bash
# Copy the template
cp .env.example .env
```

**OR manually create `.env` file with:**

```
OPENAI_API_KEY=sk-your-actual-api-key-here
```

**Replace** `sk-your-actual-api-key-here` with your real OpenAI API key!

---

## ✅ STEP 5: TEST THE AGENT

### Option A: Command Line Test

```bash
python agent.py
```

**You should see:**
- Agent testing 3 queries
- Verbose output showing THOUGHT/ACTION/OBSERVATION
- Successful responses

### Option B: Web Interface Test

```bash
streamlit run app.py
```

**Should open browser at:** `http://localhost:8501`

1. Enter API key in sidebar (or it auto-loads from .env)
2. Click "Initialize Agent"
3. Try query: "Check order #12345"

---

## 🎉 SUCCESS!

If both tests work, you're ready!

**Your folder now has:**
```
ecommerce_agent_project/
├── venv/              ← Created by you
├── __pycache__/       ← Auto-created
├── .env               ← Created by you (with API key)
├── .env.example
├── .gitignore
├── requirements.txt
├── mock_data.py
├── tools.py
├── agent.py
├── app.py
├── README.md
└── DEMO_SCRIPT.md
```

---

## 🆘 TROUBLESHOOTING

### "python not found"
- Use `python3` instead of `python`
- Check Python installation: `python --version`

### "pip not found"
- Use `python -m pip` instead of `pip`
- Activate venv first!

### "OpenAI API key not found"
- Check `.env` file exists
- Verify API key is correct (starts with `sk-`)
- Make sure no spaces around `=`

### "Module not found"
- Activate virtual environment first!
- Check: `(venv)` appears in terminal
- Reinstall: `pip install -r requirements.txt`

---

## ⏭️ NEXT STEPS

**Once testing works:**

Tell me you're ready, and I'll provide:
1. ✅ Git commands (step by step)
2. ✅ GitHub upload instructions
3. ✅ Deployment guide

**Don't proceed to Git until agent works locally!**

---

**Questions? Ask before moving to Git!** 🚀
