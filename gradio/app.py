import os
import sys

# Ensure local folder imports work seamlessly when app.py is called from root or inside the gradio directory
sys.path.append(os.path.dirname(os.path.abspath(__file__)))

import gradio as gr
import pandas as pd
from predict import NERPredictor
from utils import get_hero_html, get_sidebar_html, get_footer_html, SAMPLE_SENTENCES

# Load custom CSS
css_path = os.path.join(os.path.dirname(__file__), "theme.css")
with open(css_path, "r", encoding="utf-8") as f:
    custom_css = f.read()

# Initialize predictor
try:
    predictor = NERPredictor()
except Exception as e:
    print(f"Error loading predictor: {e}")
    predictor = None

def get_inference_time_html(ms=0.0):
    """
    Helper to generate a dynamic HTML widget in the sidebar showing the
    last inference duration.
    """
    active_class = "active" if ms > 0 else ""
    return f"""
    <div class="stat-metric-card {active_class}">
        <div class="stat-metric-title">Active Inference Time</div>
        <div class="stat-metric-val">{ms:.2f}<span class="stat-metric-unit">ms</span></div>
    </div>
    """

def process_ner(text):
    """
    Event handler that takes text input and returns predictions,
    dataframe table rows, and the dynamic inference widget HTML.
    """
    if not text or not text.strip():
        return [], [], get_inference_time_html(0.0)
    
    if predictor is None:
        return [("Error: Model not loaded properly.", "Error")], [], get_inference_time_html(0.0)

    # Run inference
    hl_res, tbl_res, inf_time = predictor.predict(text)

    # Reformat table dictionary entries to standard flat lists for DataFrame
    df_data = []
    for item in tbl_res:
        df_data.append([
            item["Detected Entity"],
            item["Entity Type"],
            item["Confidence Score"]
        ])

    return hl_res, df_data, get_inference_time_html(inf_time)

# Custom Gradio SaaS color theme definition
saas_theme = gr.themes.Soft(
    primary_hue=gr.themes.colors.emerald,
    neutral_hue=gr.themes.colors.slate,
    font=[gr.themes.GoogleFont("Inter"), "ui-sans-serif", "system-ui", "sans-serif"],
)

# Build the Gradio dashboard
with gr.Blocks(title="Named Entity Recognition SaaS") as demo:
    
    # Hero Title Banner
    gr.HTML(value=get_hero_html())

    # Main Grid (Workspace columns: scale 3 for main area, 1 for info sidebar)
    with gr.Row():
        
        # Left Main Column
        with gr.Column(scale=3):
            
            # Input Area Card
            with gr.Column(elem_classes="input-card"):
                input_text = gr.Textbox(
                    label="Input Text for Named Entity Analysis",
                    placeholder="Enter or paste paragraphs here...",
                    lines=5,
                    max_lines=15,
                    elem_id="input-text-area"
                )
                
                with gr.Row():
                    clear_btn = gr.Button("Clear Text", elem_id="clear-btn", scale=1)
                    analyze_btn = gr.Button("Analyze Entities", elem_id="analyze-btn", variant="primary", scale=2)
                
                # Interactive examples selector
                gr.Examples(
                    examples=SAMPLE_SENTENCES,
                    inputs=input_text,
                    label="Click a sample sentence to test:"
                )

            # Results View Area
            with gr.Column(elem_classes="fade-in-up"):
                gr.Markdown("### Recognition Results")
                
                # Color coded entity legend
                gr.HTML(value="""
                <div class="legend-container">
                    <div class="legend-item">
                        <span class="legend-dot legend-person"></span>
                        <span class="legend-text">Person</span>
                    </div>
                    <div class="legend-item">
                        <span class="legend-dot legend-organization"></span>
                        <span class="legend-text">Organization</span>
                    </div>
                    <div class="legend-item">
                        <span class="legend-dot legend-location"></span>
                        <span class="legend-text">Location</span>
                    </div>
                    <div class="legend-item">
                        <span class="legend-dot legend-miscellaneous"></span>
                        <span class="legend-text">Miscellaneous</span>
                    </div>
                </div>
                """)
                
                # Entity Highlight component
                output_highlights = gr.HighlightedText(
                    label="Annotated Text",
                    combine_adjacent=True,
                    elem_classes="highlighted-text-view"
                )
                
                # Detailed analysis table
                output_table = gr.DataFrame(
                    headers=["Detected Entity", "Entity Type", "Confidence Score"],
                    datatype=["str", "str", "str"],
                    column_count=(3, "fixed"),
                    elem_classes="table-wrap",
                    interactive=False
                )
                
        # Right Sidebar Column
        with gr.Column(scale=1):
            with gr.Column(elem_classes="sidebar-card"):
                # Dynamic performance component (placed first in sidebar)
                sidebar_performance = gr.HTML(value=get_inference_time_html(0.0))
                
                # Static model details
                gr.HTML(value=get_sidebar_html())

    # Page Footer
    gr.HTML(value=get_footer_html())

    # --- Interaction Logic Bindings ---
    # Trigger inference on button click
    analyze_btn.click(
        fn=process_ner,
        inputs=input_text,
        outputs=[output_highlights, output_table, sidebar_performance],
        api_name="analyze"
    )
    
    # Trigger inference on pressing enter inside textbox with Shift key
    input_text.submit(
        fn=process_ner,
        inputs=input_text,
        outputs=[output_highlights, output_table, sidebar_performance]
    )

    # Clear input and reset outputs
    def reset_ui():
        return "", [], get_inference_time_html(0.0), []

    clear_btn.click(
        fn=reset_ui,
        inputs=[],
        outputs=[input_text, output_highlights, sidebar_performance, output_table]
    )

if __name__ == "__main__":
    # Launch locally on default port 7860
    demo.launch(server_name="127.0.0.1", server_port=7860, share=False, theme=saas_theme, css=custom_css)
