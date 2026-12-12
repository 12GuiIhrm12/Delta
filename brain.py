import ollama 

MODEL = "Delta1.0:9b"

class Delta:
    def __init__(self, device='pc'):
        self.messages = []; 
        self.device  = device; 

    # Answer it
    def answer(self, content: str) -> str:
        self.messages.append({"role": "user", "content": content}); 
        
        answer = ollama.chat(model=MODEL, messages=self.messages, think=False)
        self.messages.append(answer.message)

        return answer.message.content;