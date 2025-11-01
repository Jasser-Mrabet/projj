"""
Main entry point for Maktoob
Launches the Gradio web interface for Arabic text generation.
"""

from gradio_app import app

if __name__ == "__main__":
    print("Starting Maktoob - Arabic Text Generation System")
    print("Launching Gradio interface...")
    app.launch(share=False, server_name="127.0.0.1", server_port=7860) 