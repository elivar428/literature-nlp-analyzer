from openai import OpenAI, completions
import os
from dotenv import load_dotenv

load_dotenv()
OPENAI_API_KEY = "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"
client = OpenAI(
    api_key=os.environ.get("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")
)

prompt = f"""
Context: I am a high-achieving sophomore who is taking an English 10 Honors class at a very rigorous and academically challenging high school in the US.
Objective: Write an essay answering the prompt “How does the division of social classes in Afghanistan as portrayed by Khaled Hosseini establish economic oppression toward certain groups of people?”.
Style: The style should be similar to how essays at the high-school level are written. The style should reflect the writing level of an honors high school student and should focus on flow between sentences and using terms that are relevant to the topic.
Tone: The tone should be informative and formal, refraining from using colloquial terms.
Audience: The intended audience is a highly educated high school professor.
Response: It should include an intro with a hook, 3 body paragraphs with 3 pieces of evidence each and 2 sentences of commentary for each piece of evidence, and a conclusion tying everything up together.
"""
    
response = client.chat.completions.create(
    model="gpt-4",
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": prompt}
    ]
)

print(response.choices[0].message)


