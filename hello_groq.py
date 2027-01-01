from dotenv import load_dotenv
from groq import Groq

load_dotenv()  # Load environment variables from the .env file
client = Groq()  # Initialize the Groq client
MODEL = "openai/gpt-oss-20b"  # The model to use


def ask(messages):
    """
    Send a conversation to Groq, print the reply and return it.

    Args:
        messages (list): Dictionaries, each with a "role" and "content".

    Returns:
        str: The model's reply.
    """
    response = client.chat.completions.create(
        model=MODEL,
        messages=messages,
        max_completion_tokens=1000,
    )

    choice = response.choices[0]
    print(choice.message.content)
    print("Stop reason:", choice.finish_reason)
    print("Tokens used:", response.usage.total_tokens, "\n")

    return choice.message.content


messages = [
    {"role": "system", "content": "You explain things simply in two sentences."},
    {"role": "user", "content": "My name is Wilfred. What is a SACCO?"},
]
answer = ask(messages)

# No history sent: the model can't know your name.
# It only knows what is in the messages you send.
ask([{"role": "user", "content": "What is my name?"}])

# History sent: now it can answer, because your name is in the messages.
messages.append({"role": "assistant", "content": answer})
messages.append({"role": "user", "content": "What is my name?"})
ask(messages)