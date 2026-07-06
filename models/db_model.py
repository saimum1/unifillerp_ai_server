# models/db_model.py
from Feed.actions import ACTION_MAP
# Import all the functions
from Feed.database_functions import get_buyer_list, get_noc_pending, get_subcategories 

class DirectDbModel:
    def __init__(self):
        # Map string names to actual python functions
        self.function_registry = {
            "get_buyer_list": get_buyer_list,
            "get_noc_pending": get_noc_pending,
            "get_subcategories": get_subcategories
        }

    def get_ai_context(self):
        """Gives the AI the simple trigger list"""
        context = []
        for func_name, triggers in ACTION_MAP.items():
            context.append(f"- If user asks about: {triggers}, return exactly: {func_name}")
        return "\n".join(context)

    def execute_matched_function(self, function_name, params):
        """Finds the function and runs it"""
        func = self.function_registry.get(function_name)
        
        if not func:
            return {"error": "Function not found in Python."}
        
        try:
            # If the AI found a style_id, pass it to the function
            if "style_id" in params and params["style_id"] is not None:
                return func(params["style_id"])
            else:
                # Run function without parameters
                return func()
        except Exception as e:
            return {"error": str(e)}

# Global instance
db_model = DirectDbModel()