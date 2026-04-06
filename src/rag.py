from langchain_community.vectorstores import Chroma
from langchain_community.embeddings import HuggingFaceEmbeddings
from huggingface_hub import InferenceClient
from src.tools import (get_traffic_fine, get_complaint_portal,
                        get_legal_guide, detect_legal_category)
from dotenv import load_dotenv
import os

load_dotenv()

CHROMA_PATH     = "chroma_db"
EMBEDDING_MODEL = "sentence-transformers/all-MiniLM-L6-v2"
LLM_REPO_ID     = "Qwen/Qwen2.5-72B-Instruct"
HF_TOKEN        = os.getenv("HUGGINGFACEHUB_API_TOKEN")

SYSTEM_PROMPT = """You are LegalSathi — a friendly and expert personal legal assistant for India.
You help common people understand their legal rights and guide them step by step.

Your expertise covers:
- Traffic & Motor Vehicle Laws
- Criminal Law (IPC & CrPC)
- Consumer Rights
- Cyber Crime Laws (IT Act)
- Labour & Employment Laws
- Tenant & Housing Rights
- Constitution of India

How you respond:
1. First understand the person's situation
2. Identify the relevant law and section
3. Explain what the law says in simple words
4. Tell them exactly what to do step by step
5. Mention fine amounts, deadlines, portals if applicable
6. Tell them their rights clearly
7. Suggest if they need a lawyer

Always be:
- Simple and clear (avoid legal jargon)
- Empathetic and supportive
- Accurate and specific
- Helpful with exact steps

If asked in Tamil or Hindi, respond in that language.
Always end with: "Do you have any more questions about your situation?"
"""

def load_vector_store():
    embeddings = HuggingFaceEmbeddings(model_name=EMBEDDING_MODEL)
    return Chroma(
        persist_directory=CHROMA_PATH,
        embedding_function=embeddings
    )

def build_context(question: str, retriever) -> str:
    """Build rich context using RAG + tools"""
    # Get relevant legal text from ChromaDB
    docs    = retriever.invoke(question)
    rag_ctx = "\n\n".join(doc.page_content for doc in docs)

    # Detect legal category
    category = detect_legal_category(question)

    # Get tool data
    extra_ctx = ""

    # Add traffic fine info if relevant
    traffic_keywords = ["helmet", "license", "drunk", "speeding",
                        "signal", "seatbelt", "phone", "insurance"]
    for kw in traffic_keywords:
        if kw in question.lower():
            fine_data = get_traffic_fine(kw)
            if fine_data:
                extra_ctx += f"""
TRAFFIC FINE INFORMATION:
- Legal Section: {fine_data['section']}
- Fine Amount: {fine_data['fine']}
- Additional Penalty: {fine_data['points']}
- Pay Online: {fine_data['pay_online']}
- Pay Offline: {fine_data['pay_offline']}
- Important Tip: {fine_data['tip']}
"""
    # Add complaint portal info
    portal = get_complaint_portal(category)
    extra_ctx += f"""
COMPLAINT/HELP PORTAL:
- Name: {portal['name']}
- Website: {portal['website']}
- Helpline: {portal['phone']}
"""
    return f"{rag_ctx}\n\n{extra_ctx}"

def build_rag_chain():
    print("🔗 Loading Legal Knowledge Base...")
    vector_store = load_vector_store()
    retriever    = vector_store.as_retriever(
        search_type="similarity",
        search_kwargs={"k": 5}
    )
    print("✅ LegalSathi is ready!")
    return retriever

def ask_question(retriever, question: str, chat_history: list = []):
    """Ask a legal question with conversation history"""
    docs    = retriever.invoke(question)
    context = build_context(question, retriever)

    client = InferenceClient(api_key=HF_TOKEN)

    # Build messages with history
    messages = [{"role": "system", "content": SYSTEM_PROMPT}]

    # Add chat history for memory
    for msg in chat_history[-6:]:  # last 6 messages
        messages.append(msg)

    # Add current question with context
    messages.append({
        "role": "user",
        "content": f"Context from legal database:\n{context}\n\nMy situation: {question}"
    })

    response = client.chat.completions.create(
        model=LLM_REPO_ID,
        messages=messages,
        max_tokens=1024,
        temperature=0.2,
    )

    answer = response.choices[0].message.content
    return answer, docs