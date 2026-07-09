# # controllers/agent_controller.py
# from models.db_model import db_model
# from services.ollama_service import OllamaService

# class AgentController:
#     @staticmethod
#     def process_query(user_question: str) -> str:
#         try:
#             # 1. AI matches the word to a function name
#             ai_decision = OllamaService.decide_function(user_question)
#             func_name = ai_decision.get("function")
#             style_id = ai_decision.get("style_id")
            
#             # Prepare parameters for the executor
#             params = {}
#             if func_name and style_id:
#                 params = {"style_id": style_id}

#             print(f"🧠 AI chose function: {func_name} with params: {params}")

#             if not func_name:
#                 return "I don't know which function to use for that."

#             # 2. Python directly executes the Python function
#             db_results = db_model.execute_matched_function(func_name, params)

#             # 3. AI summarizes the result
#             return OllamaService.summarize(user_question, db_results)

#         except Exception as e:
#             return f"Error: {str(e)}"


# controllers/agent_controller.py
from models.db_model import db_model
from services.ollama_service import OllamaService

class AgentController:
    
    # THE CACHE: Stores user questions as "keys" and AI decisions as "values"
    # Example: {"show me buyers": {"function": "get_buyer_list", "style_id": None}}
    _query_cache = {}

    @staticmethod
    def process_query(user_question: str) -> str:
        try:
            # 1. NORMALIZE & EMBED TEXT (Make it lowercase and remove extra spaces)
            embedded_key = " ".join(user_question.lower().split())

            # 2. CHECK CACHE (Instant lookup, 0.00 seconds)
            if embedded_key in AgentController._query_cache:
                print(f"⚡ CACHE HIT: Skipping AI, using cached decision for '{embedded_key}'")
                ai_decision = AgentController._query_cache[embedded_key]
            else:
                # 3. CACHE MISS: Ask the AI (Takes 1-2 seconds)
                print(f"🧠 CACHE MISS: Asking AI to decide...")
                ai_decision = OllamaService.decide_function(user_question)
                
                # Save the AI's answer to the cache for next time
                AgentController._query_cache[embedded_key] = ai_decision

            func_name = ai_decision.get("function")
            style_id = ai_decision.get("style_id")
            
            # Prepare parameters for the executor
            params = {}
            if func_name and style_id:
                params = {"style_id": style_id}

            print(f"⚙️ Executing: {func_name} with params: {params}")

            if not func_name:
                return "I don't know which function to use for that."

            # 4. Execute Database Function
            db_results = db_model.execute_matched_function(func_name, params)

            # 5. AI summarizes the result
            return OllamaService.summarize(user_question, db_results)

        except Exception as e:
            return f"Error: {str(e)}"