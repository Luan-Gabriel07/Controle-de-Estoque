import firebase_admin
from firebase_admin import credentials, db
from pathlib import Path
import streamlit as st

BASE_DIR = Path(__file__).resolve().parent.parent

if "firebase" in st.secrets:
    credencial = credentials.Certificate(
        dict(st.secrets["firebase"])
    )
else:
    credencial = credentials.Certificate(
        BASE_DIR / "firebase-credentials.json"
    )

firebase_admin.initialize_app(credencial, {
    "databaseURL": "https://controle-de-estoque-ea92e-default-rtdb.firebaseio.com/"
})