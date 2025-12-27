import streamlit as st

class ResultPanel:
    def show_expression(self, expr):
        st.subheader("Detected Expression")
        st.code(expr)

    def show_solution(self, sol):
        st.subheader("Solution")
        st.success(sol)
