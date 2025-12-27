import streamlit as st
from frontend.components.canvas_view import CanvasView
from frontend.components.toolbar import ToolBar
from frontend.components.result_panel import ResultPanel
from services.image_service import ImageService
from services.ocr_service import OCRService
from services.math_service import MathService
from frontend.theme import Theme

def run():
    Theme().apply()
    st.title("✍️ Math Canvas")

    canvas = CanvasView().render()
    toolbar = ToolBar()
    result_panel = ResultPanel()

    ocr_service = OCRService()
    image_service = ImageService()
    math_service = MathService()

    if toolbar.render():
        if canvas.image_data is not None:
            path = image_service.save(canvas.image_data)
            expr = ocr_service.extract_expression(path)
            result_panel.show_expression(expr)
            result_panel.show_solution(math_service.solve(expr))

