import ollama 
from tools import REGISTRY

MODEL = "Delta1.0:9b"
MAX_STEPS = 6

class Delta:
    # Constructor
    def __init__(self, device='pc'):
        self.messages = []
        self.device  = device
        self.tools = {n: t for n, t in REGISTRY.items()}

    # Answer it
    def answer(self, content: str) -> str:
        self.messages.append({"role": "user", "content": content}); 
        ttools = [t.func for t in self.tools.values()]

        for _ in range(MAX_STEPS):
            # Setup Model
            response = ollama.chat(
                model = MODEL,
                messages = self.messages,
                tools = ttools,
                think = True
            )
            self.messages.append(response.message)

            def clean(text: str) -> str:
                return text.split("</think>")[0].strip()

            content = clean(response.message.content or "")

            if not response.message.tool_calls:
                self.messages.append({"role": "assistant", "content": content})
                return content

            self.messages.append({
                "role": "assistant",
                "content": content,
                "tool_calls": response.message.tool_calls,
            })

            for call in response.message.tool_calls:
                name = call.function.name
                args = call.function.arguments

                try:
                    result = self.tools[name].func(**args)
                except Exception as e:
                    result = f"Error: {e}"
                self.messages.append({
                    "role": "tool",
                    "tool_name": name,
                    "content": str(result)
                })
        return "Não deu certo"