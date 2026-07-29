# AI CHATBOT

while True:
    user = input("You: ")
    if user.lower() == "bye":
        print("Bot: Goodbye! Have a great day")
        break
    print("Bot: You said:", user)



# RULE-BASED CHATBOT

responses ={
    "hello":"Hi ! How can I help you?",
    "goodmorning":"Good morning! How are you?",
    "hi":"Hello!",
    "how are you":"I'm doing great!",
    "what is ai":"AI stands for Artificial Intelligence.",
    "python":"Python is one of the most popular programming languages.",
    "bye":"Goodbye!"  
} 
while True:
    user = input("You: ").lower()
    if user == "bye":
        print("Bot: responses['bye']")
        break
    print("Bot:", responses.get(user, "Sorry, I don't understand that."))



# GEMINI AI CHATBOT

import google.generativeai as genai
genai.configure(api_key="enter your api key")
model = genai.GenerativeModel("gemini-flash-latest")
print("AI Chatbot")
print("Type 'exit' to quit.\n")
while True:
    user=input("You: ")
    if user.lower() == "exit":
        print("Bot: Goodbye! ")
        break
    response = model.generate_content(user)
    print("Bot:", response.text)



# Chatbot with context and memory(History)

import google.generativeai as genai
genai.configure(api_key="enter your api key")
model = genai.GenerativeModel("gemini-flash-latest")
chat=model.start_chat(history=[])
print("AI Chatbot")
print("Type 'exit' to quit.\n")
while True:
    user=input("You: ")
    if user.lower() == "exit":
        print("Bot: Goodbye! ")
        break
    response = chat.send_message(user)
    print("Bot:", response.text)


# API

import requests
url = "https://catfact.ninja/fact"
response = requests.get(url)
print(response.json())

# joke API

import requests
url = "https://official-joke-api.appspot.com/random_joke"
response = requests.get(url)
print(response.json())


# github API

import requests
username = input("Enter your GitHub username: ")
url = f"https://api.github.com/users/{username}"
response = requests.get(url)
print(response.json())



# converting json to python 

import json
student = {
    "name": "John",
    "age": 30,
    "major": "Computer Science",
    "courses": ["Data Structures", "Algorithms", "Databases"]}
print(json.dumps(student, indent=4))



# python to json

import json
text = '{"name": "John", "age": 30, "city": "New York"}'
obj=json.loads(text)
print(obj["name"])
print(obj["age"])
print(obj["city"])


import requests
url = "https://api.agify.io?name= Ann"
response = requests.get(url)
print(response.json())
print("Name:", response.json()["name"])
print("predicted Age:", response.json()["age"])



import requests
url = "https://jsonplaceholder.typicode.com/posts"
data = {
    "title": "Learning AI",
    "body": "Today I learned about AI and its applications.",
    "userId": 1
}
response = requests.post(url, json=data)
print(response.status_code)
print(response.json())




import requests
url = "https://jsonplaceholder.typicode.com/posts"
data = {
    "Name": "ANN",
    "age": 20,
    "course": "AI",
    "city": "Kodagu"
}
response = requests.post(url, json=data)
print(response.status_code)
print(response.json())