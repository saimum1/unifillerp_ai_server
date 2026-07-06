# controllers/agent_controller.py
from models.db_model import db_model
from services.ollama_service import OllamaService

class AgentController:
    @staticmethod
    def process_query(user_question: str) -> str:
        try:
            # 1. AI matches the word to a function name
            ai_decision = OllamaService.decide_function(user_question)
            func_name = ai_decision.get("function")
            style_id = ai_decision.get("style_id")
            
            # Prepare parameters for the executor
            params = {}
            if func_name and style_id:
                params = {"style_id": style_id}

            print(f"🧠 AI chose function: {func_name} with params: {params}")

            if not func_name:
                return "I don't know which function to use for that."

            # 2. Python directly executes the Python function
            db_results = db_model.execute_matched_function(func_name, params)

            # 3. AI summarizes the result
            return OllamaService.summarize(user_question, db_results)

        except Exception as e:
            return f"Error: {str(e)}"