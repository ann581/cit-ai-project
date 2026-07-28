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

# from transformers import pipeline
# generator = pipeline('text-generation', model='Qwen/Qwen2.5-0.5B-Instruct')
# message = [
#     {
#         "role": "user",
#         "content": """Classify the sentiment.
#         Examples:
        
#         sentence:I love coorg!
#         sentiment: positive
#         sentence:I hate flood in coorg!
#         sentiment: negative
#         sentence:CIT is OK
#         sentiment: neutral
#         Now classify :
        
#         sentence:The pork in coorg is fantastic!
#         sentiment: """
#     }
# ]
# result=generator(message, max_new_tokens=20)
# print(result[0]["generated_text"][-1]["content"])


#mean , min,max, using numpy
# import numpy as np
# a=[1,2,3,4]
# mean=np.mean(a)
# min=np.min(a)
# max=np.max(a)
# print("mean:",mean)
# print("min:",min)
# print("max:",max)

# # min , max, mean using pandas
# import pandas as pd
# a=[1,3,5,7,9]
# df=pd.DataFrame(a,columns=["numbers"])
# mean=df["numbers"].mean()
# min=df["numbers"].min()
# max=df["numbers"].max()
# print("mean:",mean)
# print("min:",min)
# print("max:",max)


# Pandas
# import pandas as pd
# data = {
#     "Name": ["Alice", "Bob", "Charlie", "David"],
#     "Age": [25, 30, 35, 40],
#     "City": ["New York", "Los Angeles", "Chicago", "Houston"]
# }
# df = pd.DataFrame(data)
# print(df)



# import numpy as np

# a = np.arange(1, 6)

# print("Numbers:", a)
# print("Sum:", np.sum(a))
# print("Mean:", np.mean(a))
# print("Maximum:", np.max(a))
# print("Minimum:", np.min(a))

# import pandas as pd
# a = pd.DataFrame({
#     "Name": ["Alice", "Bob", "Charlie", "David", "Eva"],
#     "Age": [25, 30, 35, 40, 45],
#     "City": ["New York", "Los Angeles", "Chicago", "Houston", "Phoenix"]
# })
# print(a)

# import matplotlib.pyplot as plt

# subjects = ["Python", "Java", "C++"]
# marks = [90, 80, 85]

# plt.bar(subjects, marks)
# plt.title("Student Marks")
# plt.xlabel("Subjects")
# plt.ylabel("Marks")
# plt.show()

# import matplotlib.pyplot as plt
# months = ["Jan", "Feb", "Mar", "Apr", "May"]
# sales = [100, 150, 200, 250, 300]
# plt.plot(months, sales)
# plt.title("Monthly Sales")
# plt.xlabel("Months")
# plt.ylabel("Sales")
# plt.show()

# using seaborn
import seaborn as sns

import matplotlib.pyplot as plt

x = [1, 2, 3, 4, 5]
y = [10, 20, 15, 25, 30]

sns.lineplot(x=x, y=y)
plt.title("Line Plot")
plt.show()

from sklearn.model_selection import train_test_split

X = [[1], [2], [3], [4], [5]]
y = [2, 4, 6, 8, 10]

X_train, X_test, y_train, y_test = train_test_split(
    X, y, test_size=0.2, random_state=42
)

print("Training Data:", X_train)
print("Testing Data:", X_test)

import torch

a = torch.tensor([10, 20, 30])
b = torch.tensor([1, 2, 3])

c = a + b
print(c)

from transformers import pipeline
generator = pipeline('text-generation', model='gpt2')
result = generator("artificial intelligence is transforming the world", max_length=50)
print(result[0]['generated_text'])