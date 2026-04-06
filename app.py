import streamlit as st
from src.rag import build_rag_chain, ask_question

st.set_page_config(
    page_title="NEEDHI AI — Your Personal Lawyer",
    page_icon="⚖️",
    layout="wide"
)

# ── CSS Styling ───────────────────────────────────────────
st.markdown("""
<style>
.legal-header {
    background: linear-gradient(135deg, #1a1a2e, #16213e);
    padding: 20px;
    border-radius: 10px;
    margin-bottom: 20px;
    text-align: center;
}
.category-badge {
    background: #0f3460;
    color: white;
    padding: 4px 12px;
    border-radius: 20px;
    font-size: 12px;
    margin: 2px;
    display: inline-block;
}
</style>
""", unsafe_allow_html=True)

# ── Header ────────────────────────────────────────────────
st.markdown("""
<div class="legal-header">
    <h1>⚖️ NEEDHI AI</h1>
    <p>Your Personal AI Lawyer — Know Your Rights, Take the Right Action</p>
    <p>
        <span class="category-badge">🚗 Traffic</span>
        <span class="category-badge">⚖️ Criminal</span>
        <span class="category-badge">🛒 Consumer</span>
        <span class="category-badge">💻 Cyber</span>
        <span class="category-badge">👷 Labour</span>
        <span class="category-badge">🏠 Tenant</span>
    </p>
</div>
""", unsafe_allow_html=True)

# ── Load chain ────────────────────────────────────────────
@st.cache_resource
def get_chain():
    with st.spinner("⚖️ Loading Legal Knowledge Base..."):
        return build_rag_chain()

retriever = get_chain()

# ── Session state ─────────────────────────────────────────
if "messages"     not in st.session_state:
    st.session_state.messages     = []
if "chat_history" not in st.session_state:
    st.session_state.chat_history = []

# ── Sidebar ───────────────────────────────────────────────
with st.sidebar:
    st.header("⚖️ NEEDHI AI")
    st.caption("Your Personal AI Lawyer")
    st.divider()

    st.subheader("💡 Try These Questions")

    situations = {
        "🚗 Traffic": [
            "I was caught without helmet in Chennai. What is the fine?",
            "My driving license was seized by police. What to do?",
            "I got a drunk driving challan. What should I do?",
            "How to pay traffic challan online?",
        ],
        "⚖️ Criminal": [
            "Police arrested me without reason. What are my rights?",
            "How to file an FIR?",
            "Someone is threatening me. What should I do?",
        ],
        "🛒 Consumer": [
            "Amazon didn't deliver my order but charged me. What to do?",
            "I bought a defective product. How to get refund?",
            "Hospital overcharged me. Can I complain?",
        ],
        "💻 Cyber": [
            "I got cheated online and lost ₹50,000. What to do?",
            "Someone hacked my bank account. Help!",
            "I am getting threatening messages on WhatsApp.",
        ],
        "👷 Labour": [
            "My employer is not paying my salary. What can I do?",
            "I was fired without notice. Is this legal?",
            "My PF is not being deposited. What to do?",
        ],
        "🏠 Tenant": [
            "My landlord is not returning my security deposit.",
            "Landlord wants to evict me illegally. My rights?",
        ],
    }

    for category, questions in situations.items():
        with st.expander(category):
            for q in questions:
                if st.button(q, use_container_width=True, key=q):
                    st.session_state.auto_query = q

    st.divider()
    st.caption("🌐 Supports English, Tamil & Hindi")
    st.caption("⚠️ For serious cases, always consult a real lawyer")

    if st.button("🗑️ Clear Chat", use_container_width=True):
        st.session_state.messages     = []
        st.session_state.chat_history = []
        st.rerun()

# ── Welcome message ───────────────────────────────────────
if len(st.session_state.messages) == 0:
    with st.chat_message("assistant"):
        st.markdown("""
### 👋 Vanakkam! Namaste! Hello!

I am **NEEDHI AI** — your personal AI lawyer for India. 🇮🇳

I can help you with:

| Area | Examples |
|------|---------|
| 🚗 **Traffic Laws** | Fines, challans, licence issues |
| ⚖️ **Criminal Law** | FIR, arrest rights, bail |
| 🛒 **Consumer Rights** | Refunds, defective products |
| 💻 **Cyber Crime** | Online fraud, hacking |
| 👷 **Labour Laws** | Salary, PF, wrongful termination |
| 🏠 **Tenant Rights** | Deposit, eviction, rent |

**Just tell me your situation in English, Tamil, or Hindi!**

Example: *"I was caught driving without helmet in Coimbatore. What should I do?"*
        """)

# ── Display chat history ──────────────────────────────────
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# ── Handle sidebar button ─────────────────────────────────
if "auto_query" in st.session_state:
    user_input = st.session_state.pop("auto_query")
else:
    user_input = None

# ── Chat input ────────────────────────────────────────────
prompt = st.chat_input(
    "Describe your legal situation... (English / Tamil / Hindi)"
) or user_input

if prompt:
    # Show user message
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    # Get legal advice
    with st.chat_message("assistant"):
        with st.spinner("⚖️ Researching law for your situation..."):
            try:
                answer, sources = ask_question(
                    retriever,
                    prompt,
                    st.session_state.chat_history
                )
                st.markdown(answer)

                # Update chat history for memory
                st.session_state.chat_history.append(
                    {"role": "user", "content": prompt}
                )
                st.session_state.chat_history.append(
                    {"role": "assistant", "content": answer}
                )

                # Show sources
                if sources:
                    with st.expander("📚 Legal Sources Referenced"):
                        for i, doc in enumerate(sources, 1):
                            cat  = doc.metadata.get("category", "general")
                            page = doc.metadata.get("page", "N/A")
                            st.markdown(f"**Source {i} — {cat.upper()} | Page {page}:**")
                            st.text(doc.page_content[:200] + "...")
                            st.divider()

            except Exception as e:
                st.error(f"❌ Error: {str(e)}")
                import traceback
                st.code(traceback.format_exc())

    st.session_state.messages.append({
        "role": "assistant",
        "content": answer if "answer" in locals() else "Error occurred"
    })