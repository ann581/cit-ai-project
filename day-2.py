# from transformers import AutoTokenizer, AutoModelForCausalLM
# tokenizer = AutoTokenizer.from_pretrained("google/flan-t5-base")
# model = AutoModelForCausalLM.from_pretrained("google/flan-t5-base")
# prompt="""
# classify the following text into positive, negative or neutral 
# sentence: The delivery was late but the food was amazing
# sentiment: """
# inputs = tokenizer(prompt, return_tensors="pt")
# outputs = model.generate(**inputs,max_new_tokens=10)
# result_text=(tokenizer.decode(outputs[0], skip_special_tokens=True))
# print(result_text)

from transformers import pipeline
generator = pipeline('text-generation', model='Qwen/Qwen2.5-0.5B-Instruct')
message = [
    {
        "role": "user",
        "content": """Classify the sentiment.
        Examples:
        
        sentence:I love coorg!
        sentiment: positive
        sentence:I hate flood in coorg!
        sentiment: negative
        sentence:CIT is OK
        sentiment: neutral
        Now classify :
        
        sentence:The pork in coorg is fantastic!
        sentiment: """
    }
]
result=generator(message, max_new_tokens=20)
print(result[0]["generated_text"][-1]["content"])