import streamlit as st

class Theme:
    def apply(self):
        st.markdown("""
        <style>
        .stApp {
            background-color: #0f0f0f;
            color: white;
        }
        </style>
        """, unsafe_allow_html=True)
