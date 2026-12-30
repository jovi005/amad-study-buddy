import os
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()  # reads your .env file

client = OpenAI(
    base_url="https://integrate.api.nvidia.com/v1",
    api_key=os.getenv("NVIDIA_API_KEY"),
)

response = client.chat.completions.create(
    model="nvidia/nemotron-3-nano-omni-30b-a3b-reasoning",
    messages=[
        {"role": "user", "content": "Write a fun one-line slogan for an AI study app."},
    ],
    temperature=0.1,
)

print(response.choices[0].message.content)