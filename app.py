# app.py
"""
Gradio Frontend for Tasmania Backpacker Bot
-------------------------------------------
- Connects to LangChain ReAct Agent via process_query()
- Keeps chat memory via session_id (per-session continuity)
- Displays only the latest answer per user message
- Compatible with LangChain v0.3+ and Gradio v4+
"""

import gradio as gr
from agent import process_query
from config import config

# -------------------------------------------------------------------
# CHAT LOGIC
# -------------------------------------------------------------------
def on_submit(message, history):
    session_id = "tas_session"
    result = process_query(message, session_id=session_id)
    answer = result.get("answer", "No answer generated.")
    sources = result.get("sources", "").strip()

    full_response = f"**Answer:** {answer}"
    if sources and sources not in ["-", "—", "No sources found."]:
        full_response += f"\n\n**Sources:** {sources}"

    return full_response



# -------------------------------------------------------------------
# OPTIONAL RESET BUTTON LOGIC
# -------------------------------------------------------------------
def clear_chat():
    """Resets the conversation memory for the demo session."""
    from agent import session_histories, session_memories
    session_id = "tas_session"
    if session_id in session_histories:
        del session_histories[session_id]
    if session_id in session_memories:
        del session_memories[session_id]
    return "🌿 Adventure memory cleared! Ready for new discoveries!"


# -------------------------------------------------------------------
# CUSTOM CSS - Green, Yellow, Orange Theme
# -------------------------------------------------------------------
custom_css = """
/* Main container styling */
.gradio-container {
    background: linear-gradient(135deg, #f5f7fa 0%, #c3cfe2 100%);
    font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif;
    min-height: 100vh;
}

/* Header styling */
h1 {
    color: white !important;
    text-shadow: 2px 2px 4px rgba(0,0,0,0.3) !important;
    background: none !important;
    -webkit-background-clip: unset !important;
    -webkit-text-fill-color: white !important;
    background-clip: unset !important;
}

/* Submit button - RED theme */
.custom-submit, button[type="submit"], .submit-button {
    background: linear-gradient(45deg, #f44336, #d32f2f) !important;
    color: white !important;
    border: none !important;
    border-radius: 20px !important;
    padding: 12px 24px !important;
    font-weight: bold !important;
    transition: all 0.3s ease !important;
    box-shadow: 0 4px 12px rgba(244, 67, 54, 0.4) !important;
}

.custom-submit:hover, button[type="submit"]:hover, .submit-button:hover {
    background: linear-gradient(45deg, #d32f2f, #f44336) !important;
    transform: translateY(-2px) !important;
    box-shadow: 0 6px 16px rgba(244, 67, 54, 0.5) !important;
}

/* Chat interface styling */
.chatbot {
    background: rgba(255, 255, 255, 0.95);
    border-radius: 15px;
    box-shadow: 0 8px 32px rgba(0,0,0,0.1);
    border: 2px solid rgba(76, 175, 80, 0.2);
}

/* Example buttons styling - green to orange progression */
.examples button {
    background: linear-gradient(45deg, #4caf50, #8bc34a);
    color: white;
    border: none;
    border-radius: 20px;
    padding: 10px 16px;
    margin: 4px;
    transition: all 0.3s ease;
    box-shadow: 0 2px 8px rgba(76, 175, 80, 0.3);
    font-weight: 500;
}

.examples button:nth-child(2) {
    background: linear-gradient(45deg, #8bc34a, #cddc39);
    box-shadow: 0 2px 8px rgba(139, 195, 74, 0.3);
}

.examples button:nth-child(3) {
    background: linear-gradient(45deg, #cddc39, #ffeb3b);
    color: #2e7d32;
    box-shadow: 0 2px 8px rgba(205, 220, 57, 0.3);
}

.examples button:nth-child(4) {
    background: linear-gradient(45deg, #ffeb3b, #ffc107);
    color: #2e7d32;
    box-shadow: 0 2px 8px rgba(255, 235, 59, 0.3);
}

.examples button:nth-child(5) {
    background: linear-gradient(45deg, #ffc107, #ff9800);
    color: white;
    box-shadow: 0 2px 8px rgba(255, 193, 7, 0.3);
}

.examples button:nth-child(6) {
    background: linear-gradient(45deg, #ff9800, #ff5722);
    color: white;
    box-shadow: 0 2px 8px rgba(255, 152, 0, 0.3);
}

.examples button:hover {
    transform: translateY(-2px);
    box-shadow: 0 4px 12px rgba(0,0,0,0.15);
}

/* Reset button styling - RED as requested */
button[data-testid="Reset Chat"] {
    background: linear-gradient(45deg, #f44336, #d32f2f) !important;
    color: white !important;
    border: none !important;
    border-radius: 20px !important;
    padding: 10px 20px !important;
    font-weight: bold !important;
    transition: all 0.3s ease !important;
    box-shadow: 0 4px 8px rgba(244, 67, 54, 0.4) !important;
}

button[data-testid="Reset Chat"]:hover {
    background: linear-gradient(45deg, #d32f2f, #f44336) !important;
    transform: translateY(-2px) !important;
    box-shadow: 0 6px 12px rgba(244, 67, 54, 0.5) !important;
}

/* Additional button targeting for Gradio */
button, .btn, .gr-button {
    background: linear-gradient(45deg, #f44336, #d32f2f) !important;
    color: white !important;
    border: none !important;
    border-radius: 20px !important;
    font-weight: bold !important;
    transition: all 0.3s ease !important;
    box-shadow: 0 4px 8px rgba(244, 67, 54, 0.4) !important;
}

button:hover, .btn:hover, .gr-button:hover {
    background: linear-gradient(45deg, #d32f2f, #f44336) !important;
    transform: translateY(-2px) !important;
    box-shadow: 0 6px 12px rgba(244, 67, 54, 0.5) !important;
}

/* Input field styling */
textarea, input {
    border: 2px solid rgba(76, 175, 80, 0.3);
    border-radius: 10px;
    background: rgba(255, 255, 255, 0.9);
    transition: all 0.3s ease;
    box-shadow: 0 2px 8px rgba(0,0,0,0.05);
}

textarea:focus, input:focus {
    border-color: #4caf50;
    box-shadow: 0 0 10px rgba(76, 175, 80, 0.2);
    outline: none;
}

/* Message bubbles */
.message {
    border-radius: 15px;
    margin: 8px 0;
    padding: 12px 16px;
    box-shadow: 0 2px 8px rgba(0,0,0,0.1);
}

/* User messages - light green */
.message.user {
    background: linear-gradient(135deg, #e8f5e8, #c8e6c9);
    color: #2e7d32;
    margin-left: 20%;
    border: 1px solid rgba(46, 125, 50, 0.2);
}

/* Bot messages - light yellow */
.message.bot {
    background: linear-gradient(135deg, #fffde7, #fff9c4);
    color: #f57f17;
    margin-right: 20%;
    border: 1px solid rgba(245, 127, 23, 0.2);
}

/* Chatbot label styling - make it clearly visible */
.chatbot .label {
    color: #2e7d32 !important;
    font-size: 1.4rem !important;
    font-weight: bold !important;
    margin-bottom: 20px !important;
    display: block !important;
    text-align: left !important;
    padding-left: 10px !important;
    border-bottom: 2px solid #4caf50 !important;
    padding-bottom: 8px !important;
}

/* Example questions styling - clean and visible */
.examples {
    background: rgba(255, 255, 255, 0.95) !important;
    border-radius: 15px !important;
    padding: 20px !important;
    margin: 15px 0 !important;
    box-shadow: 0 4px 15px rgba(0,0,0,0.1) !important;
    border: 1px solid rgba(76, 175, 80, 0.2) !important;
}

.examples .example {
    background: rgba(255, 255, 255, 0.8) !important;
    color: #2e7d32 !important;
    border-radius: 12px !important;
    padding: 15px 18px !important;
    margin: 8px 4px !important;
    font-weight: 500 !important;
    box-shadow: 0 2px 8px rgba(0,0,0,0.08) !important;
    transition: all 0.3s ease !important;
    border: 1px solid rgba(76, 175, 80, 0.2) !important;
    font-size: 0.95rem !important;
    text-align: left !important;
}

.examples .example:hover {
    transform: translateY(-2px) !important;
    box-shadow: 0 6px 15px rgba(0,0,0,0.15) !important;
    background: rgba(76, 175, 80, 0.1) !important;
    border-color: #4caf50 !important;
}
"""

# -------------------------------------------------------------------
# GRADIO INTERFACE
# -------------------------------------------------------------------
with gr.Blocks(css=custom_css, title=config["ui"]["title"]) as demo:
    gr.Markdown(
        f"""
        <div style='text-align:center; padding:30px; background: linear-gradient(135deg, #667eea 0%, #4caf50 100%); border-radius:15px; margin:20px; box-shadow: 0 8px 32px rgba(0,0,0,0.15);'>
            <h1 style='font-size:3rem; margin-bottom:10px; color:white !important; text-shadow: 2px 2px 4px rgba(0,0,0,0.3); background: none !important; -webkit-text-fill-color: white !important;'>🏕️ {config['ui']['title']}</h1>
            <p style='font-size:1.3rem; color:white; margin-bottom:25px; font-weight:400; opacity:0.9;'>Your Adventure Companion for Tasmania</p>
            <div style='display:flex; justify-content:center; align-items:center; gap:15px; margin-top:25px; flex-wrap: wrap;'>
                <span style='background: rgba(255,255,255,0.2); color:white; padding:12px 20px; border-radius:25px; font-size:0.95rem; font-weight:500; backdrop-filter: blur(10px); border: 1px solid rgba(255,255,255,0.3);'>⛺ Campsites</span>
                <span style='background: rgba(255,255,255,0.2); color:white; padding:12px 20px; border-radius:25px; font-size:0.95rem; font-weight:500; backdrop-filter: blur(10px); border: 1px solid rgba(255,255,255,0.3);'>💰 Budget Calculator</span>
                <span style='background: rgba(255,255,255,0.2); color:white; padding:12px 20px; border-radius:25px; font-size:0.95rem; font-weight:500; backdrop-filter: blur(10px); border: 1px solid rgba(255,255,255,0.3);'>🏨 Accommodation</span>
                <span style='background: rgba(255,255,255,0.2); color:white; padding:12px 20px; border-radius:25px; font-size:0.95rem; font-weight:500; backdrop-filter: blur(10px); border: 1px solid rgba(255,255,255,0.3);'>🗺️ Local Tips</span>
            </div>
        </div>
        """
    )

    chatbot = gr.ChatInterface(
        fn=on_submit,
        type="messages",
        examples=config["ui"]["examples"],
        submit_btn="Send",
        theme="default",
    )

    # Optional button to clear session memory
    #gr.Button("🌿 Start New Chat").click(clear_chat, None, None)

# -------------------------------------------------------------------
# APP LAUNCH
# -------------------------------------------------------------------
if __name__ == "__main__":
    demo.launch(share=config["ui"]["share"], debug=config["ui"]["debug"])
