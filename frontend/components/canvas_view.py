from streamlit_drawable_canvas import st_canvas

class CanvasView:
    def render(self):
        return st_canvas(
            fill_color="rgba(255,255,255,0)",
            stroke_width=4,
            stroke_color="#000",
            background_color="#fff",
            height=350,
            width=700,
            drawing_mode="freedraw",
            key="canvas"
        )
