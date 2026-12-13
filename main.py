import ollama
from brain import Delta

delta = Delta()
while True:
    _input_ = str(input("Você: ")); 
    print("Delta:", delta.answer(_input_))
