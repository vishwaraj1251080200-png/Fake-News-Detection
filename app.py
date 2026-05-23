import streamlit as st
from src.predict import predict_news
from src.verify_news import verify_news

st.set_page_config(
    page_title="TruthLens News",
    page_icon="📰",
    layout="wide"
)

# ---------- HELPERS ----------
def confidence_style(result, confidence):
    opacity = confidence / 100

    if result == "REAL":
        color = f"rgba(22, 163, 74, {opacity})"
        border = "#22c55e"
        icon = "✅"
        text = "REAL NEWS"
    elif result == "FAKE":
        color = f"rgba(220, 38, 38, {opacity})"
        border = "#ef4444"
        icon = "❌"
        text = "FAKE NEWS"
    else:
        color = f"rgba(245, 158, 11, {opacity})"
        border = "#f59e0b"
        icon = "⚠️"
        text = "UNCERTAIN"

    return color, border, icon, text


def final_decision(ai_result, confidence, articles):
    trusted_count = len(articles)

    if trusted_count >= 2:
        return "REAL"

    if confidence < 70:
        return "UNCERTAIN"

    return ai_result


# ---------- CSS ----------
st.markdown("""
<style>
.stApp {
    background: linear-gradient(135deg, #020617, #0f172a, #111827);
    color: white;
}

.main-header {
    background: linear-gradient(90deg, #991b1b, #1d4ed8, #4c1d95);
    padding: 30px;
    border-radius: 0 0 30px 30px;
    box-shadow: 0 15px 40px rgba(0,0,0,0.45);
}

.logo {
    font-size: 52px;
    font-weight: 900;
}

.tagline {
    font-size: 18px;
    color: #e5e7eb;
}

.breaking {
    margin-top: 25px;
    background: linear-gradient(90deg, #dc2626, #f97316);
    padding: 14px 22px;
    border-radius: 14px;
    font-weight: 800;
    color: white;
    animation: pulse 1.8s infinite;
}

@keyframes pulse {
    0% { box-shadow: 0 0 0 rgba(239,68,68,0.2); }
    50% { box-shadow: 0 0 25px rgba(239,68,68,0.7); }
    100% { box-shadow: 0 0 0 rgba(239,68,68,0.2); }
}

.hero {
    margin-top: 25px;
    background: rgba(15, 23, 42, 0.9);
    border: 1px solid #334155;
    padding: 35px;
    border-radius: 28px;
    box-shadow: 0 20px 60px rgba(0,0,0,0.4);
}

.hero-title {
    font-size: 44px;
    font-weight: 900;
}

.hero-sub {
    color: #cbd5e1;
    font-size: 18px;
    margin-top: 10px;
}

.card {
    background: rgba(15, 23, 42, 0.95);
    border: 1px solid #334155;
    padding: 28px;
    border-radius: 26px;
    margin-top: 25px;
    box-shadow: 0 18px 50px rgba(0,0,0,0.35);
}

textarea {
    background: #020617 !important;
    color: white !important;
    border: 2px solid #334155 !important;
    border-radius: 18px !important;
    font-size: 18px !important;
}

.stButton > button {
    width: 100%;
    background: linear-gradient(90deg, #ef4444, #8b5cf6, #2563eb);
    color: white;
    border: none;
    border-radius: 18px;
    padding: 17px;
    font-size: 20px;
    font-weight: 900;
    transition: 0.25s;
}

.stButton > button:hover {
    transform: translateY(-4px) scale(1.02);
    box-shadow: 0 12px 35px rgba(59,130,246,0.45);
}

.result-box {
    padding: 32px;
    border-radius: 26px;
    font-size: 36px;
    font-weight: 900;
    text-align: center;
    border: 3px solid;
    animation: resultPop 0.7s ease;
}

@keyframes resultPop {
    0% { transform: scale(0.85); opacity: 0; }
    100% { transform: scale(1); opacity: 1; }
}

.metric {
    background: #020617;
    border: 1px solid #334155;
    padding: 26px;
    border-radius: 24px;
    text-align: center;
}

.metric-label {
    color: #94a3b8;
    font-size: 15px;
}

.metric-value {
    font-size: 38px;
    font-weight: 900;
}

.source-card {
    background: #020617;
    border-left: 6px solid #3b82f6;
    border-radius: 18px;
    padding: 22px;
    margin-bottom: 16px;
}

.source-card:hover {
    transform: scale(1.01);
    transition: 0.2s;
}

.footer {
    margin-top: 45px;
    text-align: center;
    color: #94a3b8;
}
</style>
""", unsafe_allow_html=True)

# ---------- UI ----------
st.markdown("""
<div class="main-header">
    <div class="logo">📰 TruthLens News</div>
    <div class="tagline">AI Fake News Detection + Live News Source Verification</div>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="breaking">
🚨 LIVE FACT CHECK: Paste any headline or article and verify it instantly.
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="hero">
    <div class="hero-title">Professional Fake News Detection System</div>
    <div class="hero-sub">
        Uses Machine Learning, confidence scoring, trusted source matching, and final decision logic.
    </div>
</div>
""", unsafe_allow_html=True)

st.markdown('<div class="card">', unsafe_allow_html=True)

news = st.text_area(
    "📝 Paste News Article / Headline",
    height=230,
    placeholder="Paste headline or full news article here..."
)

analyze = st.button("🔍 ANALYZE NEWS NOW")

if analyze:
    if news.strip() == "":
        st.warning("Please paste news first.")
    else:
        with st.spinner("Analyzing news with AI and checking trusted sources..."):
            ai_result, confidence = predict_news(news)
            articles = verify_news(news)
            final_result = final_decision(ai_result, confidence, articles)

        color, border, icon, text = confidence_style(final_result, confidence)

        st.markdown("## 📊 Final Detection Result")

        col1, col2, col3 = st.columns(3)

        with col1:
            st.markdown(
                f"""
                <div class="result-box" style="background:{color}; border-color:{border};">
                    {icon} {text}
                </div>
                """,
                unsafe_allow_html=True
            )

        with col2:
            st.markdown(
                f"""
                <div class="metric">
                    <div class="metric-label">AI Confidence</div>
                    <div class="metric-value">{confidence}%</div>
                </div>
                """,
                unsafe_allow_html=True
            )

        with col3:
            st.markdown(
                f"""
                <div class="metric">
                    <div class="metric-label">Verified Sources Found</div>
                    <div class="metric-value">{len(articles)}</div>
                </div>
                """,
                unsafe_allow_html=True
            )

        st.progress(int(confidence))

        st.markdown("## 🌐 Trusted News References")

        if articles:
            for article in articles:
                st.markdown(
                    f"""
                    <div class="source-card">
                        <h3>📰 {article['source']}</h3>
                        <p><b>Title:</b> {article['title']}</p>
                        <p><b>Published Time:</b> {article['time']}</p>
                        <a href="{article['url']}" target="_blank">Read full article</a>
                    </div>
                    """,
                    unsafe_allow_html=True
                )
        else:
            st.warning("No matching verified articles found from trusted sources.")

st.markdown('</div>', unsafe_allow_html=True)

st.markdown("""
<div class="card">
<h2>🧠 How Final Decision Works</h2>
<p><b>REAL:</b> If trusted sources are found or AI strongly predicts real.</p>
<p><b>FAKE:</b> If AI strongly predicts fake and no trusted sources are found.</p>
<p><b>UNCERTAIN:</b> If confidence is low.</p>
</div>
""", unsafe_allow_html=True)

st.markdown("""
<div class="footer">
TruthLens News | Python + Streamlit | AI Fake News Detection System
</div>
""", unsafe_allow_html=True)