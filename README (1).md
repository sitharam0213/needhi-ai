# ⚖️ Needhi AI — Your Personal Legal Assistant for India

<div align="center">

![Needhi AI Banner](https://img.shields.io/badge/Needhi%20AI-Your%20Personal%20Lawyer-blue?style=for-the-badge&logo=scales&logoColor=white)

[![Python](https://img.shields.io/badge/Python-3.11+-blue?style=flat-square&logo=python)](https://www.python.org/)
[![Streamlit](https://img.shields.io/badge/Streamlit-1.x-red?style=flat-square&logo=streamlit)](https://streamlit.io/)
[![LangChain](https://img.shields.io/badge/LangChain-Latest-green?style=flat-square)](https://langchain.com/)
[![HuggingFace](https://img.shields.io/badge/HuggingFace-Qwen2.5--72B-yellow?style=flat-square&logo=huggingface)](https://huggingface.co/)
[![ChromaDB](https://img.shields.io/badge/ChromaDB-Vector%20Store-purple?style=flat-square)](https://www.trychroma.com/)
[![License](https://img.shields.io/badge/License-MIT-green?style=flat-square)](LICENSE)

**நீதி AI | Needhi AI | नीति AI**

*Know Your Rights. Take the Right Action.*

[Features](#-features) • [Demo](#-demo) • [Installation](#-installation) • [Usage](#-usage) • [Tech Stack](#-tech-stack) • [Contributing](#-contributing)

</div>

---

## 📖 About

**Needhi AI** is an open-source personal legal AI assistant built specifically for India. It helps common citizens understand their legal rights, know the exact fine amounts, and get step-by-step guidance — all in **English, Tamil, and Hindi**.

Think of it as having a knowledgeable legal friend available 24/7 who can guide you through:
- Traffic challans and fines
- Criminal cases and FIR filing
- Consumer complaints
- Cyber crime reporting
- Labour disputes
- Tenant rights

> ⚠️ **Disclaimer:** Needhi AI provides legal information and guidance, not formal legal advice. For serious legal matters, always consult a qualified lawyer.

---

## ✨ Features

### 🧠 AI-Powered Legal Guidance
- Powered by **Qwen2.5-72B** — one of the most powerful free LLMs
- **RAG (Retrieval Augmented Generation)** — answers from actual Indian law texts
- **Conversation Memory** — remembers your situation across the chat

### 📚 6 Legal Areas Covered
| Area | Laws Covered |
|------|-------------|
| 🚗 **Traffic & Motor Vehicles** | Motor Vehicles Act 1988 — fines, challans, licence |
| ⚖️ **Criminal Law** | IPC, CrPC — FIR, arrest rights, bail |
| 🛒 **Consumer Rights** | Consumer Protection Act 2019 — refunds, complaints |
| 💻 **Cyber Crime** | IT Act 2000 — online fraud, hacking, blackmail |
| 👷 **Labour & Employment** | Labour Laws — salary, PF, wrongful termination |
| 🏠 **Tenant & Housing** | Rent Control Act — deposit, eviction rights |

### 🌐 Multilingual Support
- ✅ English
- ✅ Tamil (தமிழ்)
- ✅ Hindi (हिंदी)

### ⚡ Smart Tools Built-In
- 💰 **Fine Calculator** — exact fine amounts for traffic violations
- 📍 **Portal Finder** — direct links to pay challans and file complaints
- 📋 **Step-by-Step Guides** — exactly what to do in your situation
- ⚖️ **Rights Checker** — know your legal rights instantly

---

## 🎬 Demo

### Example Conversations

**English:**
```
User: I was caught driving without helmet in Chennai. What should I do?

Needhi AI: Under Section 129 of the Motor Vehicles Act, riding without
a helmet carries a fine of ₹1,000 for the first offence and ₹2,000
for repeat offences.

Here's what you should do:
1. Pay the challan online at echallan.parivahan.gov.in
2. Enter your vehicle number to find your challan
3. Pay via UPI, card or net banking
4. Download the receipt as proof

Your licence may be suspended for repeat offences.
Always wear a helmet — it protects you legally and physically!

Do you have any more questions about your situation?
```

**Tamil:**
```
User: என் employer 3 மாதமாக salary தரவில்லை. என்ன செய்வது?

Needhi AI: இது தொழிலாளர் சட்டத்தின் கீழ் தண்டனைக்குரிய குற்றம்.
உங்களுக்கு இந்த உரிமைகள் இருக்கின்றன...
```

---

## 🛠️ Installation

### Prerequisites
- Python 3.11+
- HuggingFace account (free)
- 4GB+ RAM
- Internet connection

### Step 1 — Clone the Repository
```bash
git clone https://github.com/yourusername/needhi-ai.git
cd needhi-ai
```

### Step 2 — Create Virtual Environment
```bash
python -m venv venv

# Windows
venv\Scripts\activate

# Mac/Linux
source venv/bin/activate
```

### Step 3 — Install Dependencies
```bash
pip install -r requirements.txt
```

### Step 4 — Get HuggingFace API Key
1. Go to [huggingface.co](https://huggingface.co)
2. Create a free account
3. Go to **Settings → Access Tokens**
4. Create a new token with **Read** permission
5. Copy the token

### Step 5 — Setup Environment
Create a `.env` file in the root directory:
```env
HUGGINGFACEHUB_API_TOKEN=hf_your_token_here
```

### Step 6 — Download Legal PDFs
Download and place these PDFs in the `data/` folder:

| File | Source |
|------|--------|
| `constitution.pdf` | [legislative.gov.in](https://legislative.gov.in/sites/default/files/COI_1.pdf) |
| `motor_vehicles_act.pdf` | [indiacode.nic.in](https://indiacode.nic.in/bitstream/123456789/1798/1/198859.pdf) |
| `ipc.pdf` | [indiacode.nic.in](https://indiacode.nic.in/bitstream/123456789/2263/1/186045.pdf) |
| `consumer_protection.pdf` | [indiacode.nic.in](https://indiacode.nic.in/bitstream/123456789/15272/1/consumer_protection_act_2019.pdf) |
| `it_act.pdf` | [indiacode.nic.in](https://indiacode.nic.in/bitstream/123456789/1999/3/A2000-21.pdf) |
| `labour_act.pdf` | [indiacode.nic.in](https://indiacode.nic.in/bitstream/123456789/1494/1/194723.pdf) |

### Step 7 — Ingest Legal Data
```bash
python src/ingest.py
```
This loads all legal PDFs into the ChromaDB vector database. Run this only once.

### Step 8 — Launch the App
```bash
streamlit run app.py
```

Open your browser at **http://localhost:8501** 🎉

---

## 📁 Project Structure

```
needhi-ai/
│
├── data/                          # Legal PDF documents
│   ├── constitution.pdf
│   ├── motor_vehicles_act.pdf
│   ├── ipc.pdf
│   ├── consumer_protection.pdf
│   ├── it_act.pdf
│   └── labour_act.pdf
│
├── src/
│   ├── __init__.py
│   ├── ingest.py                  # PDF loading & ChromaDB ingestion
│   ├── rag.py                     # RAG pipeline & LLM integration
│   ├── tools.py                   # Legal tools (fines, portals, guides)
│   └── agent.py                   # Agent orchestration (coming soon)
│
├── chroma_db/                     # Vector database (auto-created)
│
├── .streamlit/
│   └── config.toml                # Streamlit configuration
│
├── app.py                         # Main Streamlit application
├── requirements.txt               # Python dependencies
├── .env                           # API keys (do not commit!)
├── .gitignore
└── README.md
```

---

## 🔧 Tech Stack

| Component | Technology | Purpose |
|-----------|-----------|---------|
| **LLM** | Qwen2.5-72B-Instruct (HuggingFace) | Legal reasoning & answers |
| **Embeddings** | sentence-transformers/all-MiniLM-L6-v2 | Text vectorization |
| **Vector DB** | ChromaDB | Store & search legal documents |
| **RAG Framework** | LangChain + LangChain Core | Retrieval pipeline |
| **UI** | Streamlit | Chat interface |
| **PDF Loading** | PyPDF | Extract text from law PDFs |
| **API** | HuggingFace Inference API | Free LLM access |

### Architecture

```
User Question (English/Tamil/Hindi)
           ↓
    Needhi AI App (Streamlit)
           ↓
    ┌──────────────────────┐
    │   RAG Pipeline       │
    │                      │
    │  1. Embed question   │
    │  2. Search ChromaDB  │
    │  3. Get law chunks   │
    │  4. Add tool context │
    └──────────────────────┘
           ↓
    Qwen2.5-72B LLM (HuggingFace Cloud)
           ↓
    Legal Answer + Steps + Portal Links
```

---

## 📋 Requirements

Create `requirements.txt`:
```txt
langchain
langchain-community
langchain-core
langchain-huggingface
langchain-text-splitters
chromadb
sentence-transformers
huggingface-hub
pypdf
streamlit
python-dotenv
transformers
torch
```

---

## 💬 Usage Examples

### Traffic Violations
```
"I was caught without helmet. What is the fine?"
"My vehicle was seized by traffic police. How to get it back?"
"How to pay challan online?"
"நான் helmet இல்லாமல் போனேன், fine எவ்வளவு?"
```

### Criminal Cases
```
"Police arrested me without reason. What are my rights?"
"How to file an FIR if police refuses?"
"Someone is threatening me online"
```

### Consumer Complaints
```
"Amazon charged me but didn't deliver. What to do?"
"I bought a defective phone. How to get refund?"
"Hospital overcharged me. Can I complain?"
```

### Cyber Crime
```
"I lost ₹50,000 to online fraud. Help!"
"My bank account was hacked"
"Someone is blackmailing me on WhatsApp"
"என் account hack ஆகிவிட்டது. என்ன செய்வது?"
```

### Labour Rights
```
"Employer not paying salary for 3 months. What to do?"
"I was fired without notice. Is this legal?"
"My PF is not being deposited"
```

---

## 🗺️ Roadmap

- [x] Basic RAG pipeline with Constitution
- [x] Multi-law knowledge base (6 legal areas)
- [x] Traffic fine calculator tool
- [x] Complaint portal finder
- [x] Multilingual support (English, Tamil, Hindi)
- [x] Conversation memory
- [ ] Full AI Agent with LangGraph
- [ ] Voice input support
- [ ] Legal document generator (FIR draft, legal notice)
- [ ] WhatsApp/Telegram bot integration
- [ ] Mobile app (React Native)
- [ ] Lawyer directory integration
- [ ] Case tracker feature
- [ ] Supreme Court judgment search

---

## 🤝 Contributing

Contributions are welcome! Here's how you can help:

1. **Fork** the repository
2. **Create** a feature branch (`git checkout -b feature/AmazingFeature`)
3. **Commit** your changes (`git commit -m 'Add AmazingFeature'`)
4. **Push** to the branch (`git push origin feature/AmazingFeature`)
5. **Open** a Pull Request

### Areas Where You Can Contribute
- Add more Indian laws to the knowledge base
- Improve Tamil/Hindi responses
- Add more state-specific laws
- Improve the UI/UX
- Add more legal tools and guides
- Write tests

---

## 📜 Legal Disclaimer

> **Needhi AI is for informational purposes only.**
>
> - This tool provides general legal information, not formal legal advice
> - Laws may vary by state and situation
> - Always consult a qualified lawyer for serious legal matters
> - The creators are not responsible for actions taken based on this tool's output

---

## 📄 License

This project is licensed under the MIT License — see the [LICENSE](LICENSE) file for details.

---

## 🙏 Acknowledgements

- [LangChain](https://langchain.com/) — RAG framework
- [HuggingFace](https://huggingface.co/) — Free LLM API
- [Streamlit](https://streamlit.io/) — UI framework
- [ChromaDB](https://www.trychroma.com/) — Vector database
- [India Code](https://indiacode.nic.in/) — Legal documents source
- [Qwen Team](https://huggingface.co/Qwen) — Qwen2.5-72B model

---

## 👨‍💻 Author

**Dhatchanamoorthy**

- Built with ❤️ for the people of India 🇮🇳
- Making legal knowledge accessible to everyone

---

<div align="center">

**⚖️ Needhi AI — நீதி AI — नीति AI**

*Justice for Everyone. In Every Language.*

⭐ Star this repo if you found it helpful!

</div>
