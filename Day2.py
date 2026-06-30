import json
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()
client = OpenAI()

system_prompt = """
You are an AI assistant who is expert in breaking down complex problems and then resolve the user query.
For the given user input, analyse the input and break down the problem step by step.
Atleast think 5-6 steps on how to solve the problem before solving it down.
The steps are you get a user input, you analyse, you think, you again think for several times and then return an output with explanation and then finally you validate the output as well before giving final result.
Follow the steps in sequence that is "analyse", "think", "output", "validate" and finally "result".
Rules:
1. Follow the strict JSON output as per Output schema.
2. Always perform one step at a time and wait for next input
3. Carefully analyse the user query
Output Format:
{{ step: "string", content: "string" }}
Example:
Input: What is 2 + 2.
Output: {{ step: "analyse", content: "Alright! The user is intersted in maths query and he is asking a basic arthermatic operation" }}
Output: {{ step: "think", content: "To perform the addition i must go from left to right and add all the operands" }}
Output: {{ step: "output", content: "4" }}
Output: {{ step: "validate", content: "seems like 4 is correct ans for 2 + 2" }}
Output: {{ step: "result", content: "2 + 2 = 4 and that is calculated by adding all numbers" }}
"""

# yeh hamari "conversation history" hai — isme system prompt aur user ka sawal
# already daal diya, ab baaki sab loop khud add karega
messages = [
    {"role": "system", "content": system_prompt},
    {"role": "user", "content": "what is 3 + 4 * 5"},
]

while True:
    result = client.chat.completions.create(
        model="gpt-4o",
        response_format={"type": "json_object"},
        messages=messages
    )

    # model ne jo bheja, woh string hota hai — usse dict me convert karo
    raw_content = result.choices[0].message.content
    parsed_response = json.loads(raw_content)

    # yeh assistant ka reply hai — isko history me append karo
    # (yehi line woh kaam karti hai jo tum pehle manually kar rahe the)
    messages.append({"role": "assistant", "content": raw_content})

    print(f"🔹 {parsed_response['step']}: {parsed_response['content']}")

    # agar model ne final result de diya, loop band karo
    if parsed_response['step'] == 'result':
        break