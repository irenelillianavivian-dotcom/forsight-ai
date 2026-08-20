# ForSight AI App

Working academic prototype for CA, CMA, CS and B.Com students.

Features:
- Handwritten answer upload and Gemini AI evaluation
- Estimated exam-style marks and feedback
- Personalized mock-paper generation
- Weak-area input
- Progress dashboard prototype

## Run locally
pip install -r requirements.txt
streamlit run app.py

Add a Gemini API key in the sidebar.

## Free deployment
Streamlit Community Cloud can deploy this app for free from GitHub.
Create a GitHub repository, upload `app.py` and `requirements.txt`, then deploy `app.py` at https://share.streamlit.io/

For production, store the API key in Streamlit Secrets rather than exposing it as a field.

This is an academic prototype and is not affiliated with ICAI, ICSI or ICMAI.
