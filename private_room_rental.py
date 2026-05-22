from openai import OpenAI, completions
import os
from dotenv import load_dotenv

load_dotenv()
OPENAI_API_KEY = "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"
client = OpenAI(
    api_key=os.environ.get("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")
)

prompt = f"""
Context: We are a start-up luxury room rental service located in the Silicon Valley with a very low number of clients.
Objective: Create 1 business slogan we can use to boost our client numbers and overall business.
Style: The style should be different from other room rental business slogans in the area, standing out with wordplay. However, it should be similar to big companies like Nike and McDonanlds in how great the slogans are. It should be catchy, easy to remember, and believable. It should include characteristics of the business like trustworthiness, affordability, and genuine care for clients.
Tone: The tone should be casual and confident, ensuring the listener that they're in good hands.
Audience: The intended audience is people looking to rent a private luxury room in areas such as Oakland, Fremont, and Pleasanton.
Response: It should be a 4-5 words long.

Example 1:
User: Provide me with a catchy business slogan for my room rental business that follow the guidelines above.
Response: "Luxury Living, Affordable Elegance"

Example 2:
User: Provide me with a catchy business slogan for my room rental business that follow the guidelines above.
Response: "Indulge in Affordable Luxury"

Example 3:
User: Provide me with a catchy business slogan for my room rental business that follow the guidelines above.
Response: "Your Sanctuary, Our Priority"

Example 4:
User: Provide me with a catchy business slogan for my room rental business that follow the guidelines above.
Response: "Elegance Meets Affordability"

Example 5:
User: Provide me with a catchy business slogan for my room rental business that follow the guidelines above.
Response: "Luxury Rooms, Happy Stays"

Example 6:
User: Provide me with a catchy business slogan for my room rental business that follow the guidelines above.
Response: "Stay Grand, Pay Less"

Example 7:
User: Provide me with a catchy business slogan for my room rental business that follow the guidelines above.
Response: "Elegance Within Reach"

Example 8:
User: Provide me with a catchy business slogan for my room rental business that follow the guidelines above.
Response: "Luxury Comfort, Affordable Rates"

Example 9:
User: Provide me with a catchy business slogan for my room rental business that follow the guidelines above.
Response: "Exclusive Stays, Inclusive Prices"

Example 10:
User: Provide me with a catchy business slogan for my room rental business that follow the guidelines above.
Response:
"""
    
response = client.chat.completions.create(
    model="gpt-4",
    messages=[
        {"role": "system", "content": "You are a helpful assistant."},
        {"role": "user", "content": prompt}
    ]
)

print(response.choices[0].message)