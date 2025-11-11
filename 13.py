from openai import OpenAI
from openai.chat import ChatCompletion  
client = OpenAI()

chat = ChatCompletion()
response = chat.create(
    model="gpt-4o",
    messages=[
        {"role": "user", "content": "Hello, how are you?"},
        {"role": "assistant", "content": "I'm doing well, thank you!"},
        {"role": "user", "content": "Can you tell me a joke?"},
        {"role": "assistant", "content": "Sure! Why did the scarecrow win an award? Because he was outstanding in his field!"},
        {"role": "user", "content": "That's a good one!"},
        {"role": "assistant", "content": "Glad you liked it!"},
        {"role": "user", "content": "Tell me another joke."},
        {"role": "assistant", "content": "Why don't skeletons fight each other? They don't have the guts!"},
        {"role": "user", "content": "Haha, nice! One more, please."},
        {"role": "assistant", "content": "What do you call fake spaghetti? An impasta!"},
        {"role": "user", "content": "Thanks for the laughs!"},
        {"role": "assistant", "content": "You're welcome! Anytime you need a laugh, just ask!"},
        {"role": "user", "content": "Can you summarize the jokes you've told me?"},
        {"role": "assistant", "content": "Sure! I've told you three jokes: one about a scarecrow winning an award for being outstanding in his field, another about skeletons not fighting because they don't have the guts, and finally, a joke about fake spaghetti being called an impasta."}
    ]
)
print(response.choices[0].message)