import ollama 
from datetime import datetime

MODEL = "Delta1.0:9b"
MAX_STEPS = 6

def current_time() -> str:
    """Returns current date and time"""
    return datetime.now().strftime("%d/%m/%Y %H:%M")


class Delta:
    # Constructor
    def __init__(self, device='pc'):
        self.messages = []
        self.device  = device
        self.tools = {"current_time": current_time}

    # Answer it
    def answer(self, content: str) -> str:
        self.messages.append({"role": "user", "content": content}); 
        ttools = list(self.tools.values())

        for _ in range(MAX_STEPS):
            # Setup Model
            response = ollama.chat(
                model = MODEL,
                messages = self.messages,
                tools = ttools,
                think = True
            )
            self.messages.append(response.message)

            if not response.message.tool_calls:
                return response.message.content;

            for call in response.message.tool_calls:
                name = call.function.name
                args = call.function.arguments

                try:
                    result = self.tools[name](**args)
                except Exception as e:
                    result = f"Error: {e}"
                self.messages.append({
                    "role": "tool",
                    "tool_name": name,
                    "content": str(result)
                })
        return "Error"