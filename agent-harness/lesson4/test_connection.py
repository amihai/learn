# First run this:
# source .env

import os 
from openai import OpenAI

client = OpenAI()

response = client.responses.create(
    model=os.environ["OPENAI_MODEL"],
    input="Explain an agent harness in one sentence."
)

print(response.output_text)
