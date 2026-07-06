# from fastapi import FastAPI, HTTPException
# from pydantic import BaseModel
# from controllers.agent_controller import AgentController

# app = FastAPI(title="AI Database Agent", version="1.0")

# # Request Schema
# class ChatRequest(BaseModel):
#     question: str

# @app.get("/")
# def health_check():
#     return {"status": "AI Database Agent is running locally!"}

# @app.post("/ask")
# def ask_agent(request: ChatRequest):
#     if not request.question.strip():
#         raise HTTPException(status_code=400, detail="Question cannot be empty.")
    
#     # Delegate processing to the controller
#     answer = AgentController.process_query(request.question)
    
#     return {
#         "question": request.question,
#         "answer": answer
#     }

# if __name__ == "__main__":
#     import uvicorn
#     # Run the FastAPI server
#     uvicorn.run("app:app", host="127.0.0.1", port=8000, reload=True)








from fastapi import FastAPI, HTTPException, Request
from fastapi.responses import HTMLResponse
from pydantic import BaseModel
from controllers.agent_controller import AgentController

app = FastAPI(title="AI Database Agent", version="1.0")

# Request Schema for the API
class ChatRequest(BaseModel):
    question: str

# --- FRONTEND ROUTE ---
@app.get("/", response_class=HTMLResponse)
def serve_chat_ui():
    """Serves the chat interface to the user's browser."""
    html_content = """
    <!DOCTYPE html>
    <html lang="en">
    <head>
        <meta charset="UTF-8">
        <meta name="viewport" content="width=device-width, initial-scale=1.0">
        <title>AI Data Agent</title>
        <style>
            body { font-family: 'Segoe UI', Tahoma, Geneva, Verdana, sans-serif; background-color: #f4f4f9; margin: 0; padding: 20px; }
            .chat-container { max-width: 600px; margin: 50px auto; background: white; border-radius: 10px; box-shadow: 0 4px 10px rgba(0,0,0,0.1); overflow: hidden; }
            .chat-header { background: #007bff; color: white; padding: 15px; text-align: center; font-size: 1.2em; }
            .chat-box { height: 400px; overflow-y: auto; padding: 20px; display: flex; flex-direction: column; gap: 15px; }
            .message { padding: 10px 15px; border-radius: 20px; max-width: 80%; line-height: 1.4; }
            .user-msg { background: #007bff; color: white; align-self: flex-end; border-bottom-right-radius: 5px; }
            .ai-msg { background: #e9ecef; color: black; align-self: flex-start; border-bottom-left-radius: 5px; }
            .typing { font-style: italic; color: #888; }
            .input-area { padding: 15px; background: #f8f9fa; display: flex; gap: 10px; }
            #userInput { flex: 1; padding: 12px; border: 1px solid #ccc; border-radius: 20px; outline: none; font-size: 1em; }
            #sendBtn { padding: 12px 20px; background: #007bff; color: white; border: none; border-radius: 20px; cursor: pointer; font-size: 1em; }
            #sendBtn:hover { background: #0056b3; }
            #sendBtn:disabled { background: #aaa; cursor: not-allowed; }
        </style>
    </head>
    <body>
        <div class="chat-container">
            <div class="chat-header">🤖 Intelligent Database Agent</div>
            <div class="chat-box" id="chatBox">
                <div class="message ai-msg">Hello! Ask me anything about your styles, subcategories, or NOC data.</div>
            </div>
            <div class="input-area">
                <input type="text" id="userInput" placeholder="e.g., What is the NOC of 100% BCI cotton for style 151N?" onkeypress="handleKeyPress(event)">
                <button id="sendBtn" onclick="sendMessage()">Send</button>
            </div>
        </div>

        <script>
            const chatBox = document.getElementById('chatBox');
            const userInput = document.getElementById('userInput');
            const sendBtn = document.getElementById('sendBtn');

            function handleKeyPress(event) {
                if (event.key === 'Enter') sendMessage();
            }

            async function sendMessage() {
                const text = userInput.value.trim();
                if (!text) return;

                // Display user message
                chatBox.innerHTML += `<div class="message user-msg">${text}</div>`;
                userInput.value = '';
                sendBtn.disabled = true;

                // Show typing indicator
                const typingId = 'typing-' + Date.now();
                chatBox.innerHTML += `<div class="message ai-msg typing" id="${typingId}">Thinking...</div>`;
                chatBox.scrollTop = chatBox.scrollHeight;

                try {
                    // Call your Python FastAPI backend
                    const response = await fetch('/ask', {
                        method: 'POST',
                        headers: { 'Content-Type': 'application/json' },
                        body: JSON.stringify({ question: text })
                    });
                    
                    const data = await response.json();
                    
                    // Replace typing indicator with actual response
                    document.getElementById(typingId).innerHTML = data.answer;
                } catch (error) {
                    document.getElementById(typingId).innerHTML = "Error: Could not connect to AI.";
                }

                sendBtn.disabled = false;
                chatBox.scrollTop = chatBox.scrollHeight;
            }
        </script>
    </body>
    </html>
    """
    return html_content

# --- API ROUTE (Used by the frontend above) ---
@app.post("/ask")
def ask_agent(request: ChatRequest):
    if not request.question.strip():
        raise HTTPException(status_code=400, detail="Question cannot be empty.")
    
    # Delegate processing to the controller
    answer = AgentController.process_query(request.question)
    
    return {
        "question": request.question,
        "answer": answer
    }

if __name__ == "__main__":
    import uvicorn
    uvicorn.run("app:app", host="127.0.0.1", port=8000, reload=True)