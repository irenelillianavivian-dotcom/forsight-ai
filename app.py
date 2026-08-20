import streamlit as st
from google import genai
from PIL import Image

st.set_page_config(page_title="ForSight | AI Exam Companion", page_icon="🎯", layout="wide")

st.markdown("""
<style>
.main {background:#f7f9fc;}
.brand {font-size:34px;font-weight:800;color:#15233f;}
.tag {color:#5b6780;font-size:17px;}
.card {background:white;padding:20px;border-radius:16px;border:1px solid #e6eaf0;}
</style>
""", unsafe_allow_html=True)

st.markdown('<div class="brand">ForSight</div><div class="tag">See your mistakes. Strengthen your future.</div>', unsafe_allow_html=True)

with st.sidebar:
    st.header("ForSight AI")
    api_key = st.text_input("Gemini API key", type="password")
    course = st.selectbox("Course", ["CA Foundation","CA Intermediate","CMA","CS","B.Com"])
    subject = st.text_input("Subject", "Financial Accounting")

def ask_ai(prompt, image=None):
    if not api_key.strip():
        return None
    ai = genai.Client(api_key=api_key.strip())
    contents = [prompt] if image is None else [prompt, image]
    return ai.models.generate_content(model="gemini-2.5-flash", contents=contents).text

def demo():
    return """## Sample AI Evaluation
**Estimated Score: 7.5 / 10**

| Criterion | Result |
|---|---|
| Concept accuracy | 8/10 |
| Calculations / working | 7/10 |
| Completeness | 8/10 |
| Presentation | 7/10 |

### What you did well
- Correct overall approach.
- Good conceptual understanding.

### Mistakes to fix
1. One intermediate working step is missing.
2. The final conclusion needs to be clearer.
3. Label calculations more clearly.

### How to improve
Show all major working steps and finish with a concise conclusion.

*Demo result. Add a Gemini API key for live AI evaluation.*
"""

tabs = st.tabs(["📝 Evaluate Answer","📚 Mock Paper","📊 Progress"])

with tabs[0]:
    st.subheader("AI Handwritten Answer Checker")
    st.write("Upload a handwritten solution for AI-powered, exam-oriented feedback.")
    uploaded = st.file_uploader("Upload answer image", type=["png","jpg","jpeg","webp"])
    if uploaded:
        image = Image.open(uploaded)
        st.image(image, caption="Uploaded answer", width=500)
        if st.button("Analyze with ForSight AI", type="primary"):
            prompt = f"""
You are ForSight, an AI exam-preparation assistant for {course}, subject {subject}.
Evaluate the uploaded handwritten answer.

Return:
1. Estimated score out of 10.
2. A table covering concept accuracy, calculations/working, completeness and presentation.
3. What was done well.
4. Specific mistakes or missing points.
5. How to improve the answer.
6. Three targeted practice recommendations.

The score is an AI-generated estimate, not an official ICAI/ICSI/ICMAI mark.
"""
            with st.spinner("ForSight is evaluating the answer..."):
                result = ask_ai(prompt, image)
            st.markdown(result or demo())

with tabs[1]:
    st.subheader("Personalized Mock Paper Generator")
    weak = st.text_input("Weak chapters / topics", "Depreciation, Bank Reconciliation, Trial Balance")
    difficulty = st.select_slider("Difficulty", ["Easy","Moderate","Exam-level","Challenging"], value="Exam-level")
    count = st.slider("Number of questions", 3, 10, 5)
    if st.button("Generate Mock Paper", type="primary"):
        prompt = f"""
Create a {count}-question personalized mock paper for a {course} student studying {subject}.
Difficulty: {difficulty}. Weak areas: {weak}.
Use professional commerce-exam style, include marks for every question and mix conceptual and numerical questions.
Do not claim affiliation with ICAI, ICSI or ICMAI.
"""
        with st.spinner("Generating your mock paper..."):
            result = ask_ai(prompt)
        st.markdown(result or "Demo mock paper: Q1 depreciation (5 marks), Q2 bank reconciliation (8 marks), Q3 trial balance errors (7 marks), Q4 ledger preparation (10 marks), Q5 short conceptual questions (5 marks).")

with tabs[2]:
    st.subheader("Student Progress Dashboard")
    a,b,c,d = st.columns(4)
    a.metric("Overall Score","78%")
    b.metric("Answers Evaluated","24")
    c.metric("Mocks Completed","6")
    d.metric("Weak Chapters","4")
    st.markdown('<div class="card"><h4>Chapter Performance</h4><p>Financial Accounting — <b>86%</b></p><p>Business Economics — <b>81%</b></p><p>Cost Accounting — <b>64%</b></p><p>Taxation — <b>58%</b></p></div>', unsafe_allow_html=True)
    st.info("Prototype dashboard data is fictional. A production version would connect to a database.")

st.divider()
st.caption("ForSight © 2026 • Academic project prototype • AI-generated evaluations are estimates.")
