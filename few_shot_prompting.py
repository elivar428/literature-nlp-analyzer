from openai import OpenAI, completions #import necessary libraries for code to work
import os
from dotenv import load_dotenv

load_dotenv()
OPENAI_API_KEY = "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" #initialize API key
client = OpenAI(
    api_key=os.environ.get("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") #initialize the correct environment with our key in it
) 

few_shots = [
    {'Question' : "Provide me with a catchy business slogan for my pet healthcare insurance business that follow the guidelines in the prompt.",
     'Answer' : "Pet Care, Beyond Compare!"},
    {'Question' : "Provide me with a catchy business slogan for my pet healthcare insurance business that follow the guidelines in the prompt.",
     'Answer' : "Pawsitively Reliable Pet Insurance"},
    {'Question' : "Provide me with a catchy business slogan for my pet healthcare insurance business that follow the guidelines in the prompt.",
     'Answer' : "Paws Protected, Love Perfected"},
    {'Question' : "Provide me with a catchy business slogan for my pet healthcare insurance business that follow the guidelines in the prompt.",
     'Answer' : "Affordable Care, Unleashed Trust"},
    {'Question' : "Provide me with a catchy business slogan for my pet healthcare insurance business that follow the guidelines in the prompt.",
     'Answer' : "Paws & Peace of Mind"},    
    {'Question' : "Provide me with a catchy business slogan for my pet healthcare insurance business that follow the guidelines in the prompt.",
     'Answer' : "Trusted Pet Care, Always There"},
    {'Question' : "Provide me with a catchy business slogan for my pet healthcare insurance business that follow the guidelines in the prompt.",
     'Answer' : "Secure Tails, Secure Tales."},
    {'Question' : "Provide me with a catchy business slogan for my pet healthcare insurance business that follow the guidelines in the prompt.",
     'Answer' : "Care You Trust, Prices You Love."},
    {'Question' : "Provide me with a catchy business slogan for my pet healthcare insurance business that follow the guidelines in the prompt.",
     'Answer' : "Healthy Pets, Happy Hearts."},
] #create a list with the set of examples (shots) in order to train the model

prompt = f"""
Context: We are a start-up pet healthcare insurance business located in the Silicon Valley with a very low number of clients.
Objective: Create 1 business slogan we can use to boost our client numbers and overall business.
Style: The style should be different from other pet healthcare insurance business slogans in the area, standing out with wordplay. However, it should be similar to big companies like Nike and McDonanlds in how recognizable the slogans are. It should be catchy, easy to remember, and believable. It should include characteristics of the business like trustworthiness, affordability, and genuine care for patients.
Tone: The tone should be casual and confident, ensuring the listener that their in good hands.
Audience: The intended audience is people looking for affordable, reliable pet insurance.
Response: It should be a 4-5 words long.
""" #use the COSTAR format to create a prompt with all the necessary attributes of an efficient prompt

for few_shot in few_shots:
    prompt += f"\n\nExample:\nUser: {few_shot['Question']}\nResponse: {few_shot['Answer']}" #use a loop to iterate through the list and go through every example

prompt += "\n\nUser: Provide me with a catchy business slogan for my pet healthcare insurance business that follows the guidelines above.\nResponse:"

response = client.chat.completions.create( #use the chat completions method to predict and generate a response based on the prompt and shots
    model="gpt-4",
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": prompt}
    ]
)

print(response.choices[0].message) #as this method generates multiple responses, we take the first one @ index 0