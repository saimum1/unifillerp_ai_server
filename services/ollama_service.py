# services/ollama_service.py
import ollama
import json
from config import OLLAMA_MODEL
from models.db_model import db_model

class OllamaService:

    @staticmethod
    def decide_function(user_question):
        prompt = f"""
        You are a router. Read the user's question and return ONLY the function name.
        
        {db_model.get_ai_context()}

        If the user mentions a specific style ID number, also extract it.
        
        Return ONLY JSON format: {{"function": "function_name", "style_id": null}}
        Example: {{"function": "get_buyer_list", "style_id": null}}
        
        User: "{user_question}"
        """
        
        response = ollama.chat(model=OLLAMA_MODEL, messages=[{'role': 'user', 'content': prompt}])
        raw_text = response['message']['content'].strip()
        
        if "```" in raw_text:
            raw_text = raw_text.split("```")[1].split("```")[0].strip()
            
        return json.loads(raw_text)

    @staticmethod
    def summarize(user_question, db_data):
        if "error" in db_data:
            return db_data["error"]
        if not db_data:
            return "No data found in the database."
            
        prompt = f"""
        User asked: "{user_question}"
        Database returned: {json.dumps(db_data, indent=2, default=str)}
        
        Summarize this data simply and professionally.
        Follow these protocols strictly:
        1. Do NOT include any SQL or database jargon.
        2. IF user asked for a list return return a numbered list.
        3. IF user asked for a single item return a concise paragraph.
        4.No extra commentary, just the answer.
        5. act as ai assistant and provide a clear, concise, and professional summary of the data.
        """
        response = ollama.chat(model=OLLAMA_MODEL, messages=[{'role': 'user', 'content': prompt}])
        return response['message']['content']