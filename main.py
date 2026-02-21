import json
from dotenv import load_dotenv
load_dotenv()

from openai import OpenAI
client = OpenAI()

def main():
    print("Hello from openai-api-workflow2!")
    # topic = "The benefits of daily exercise"
    topic = input("What should the post be about? ")
    generated_post = generate_post(topic)
    print(f"Generated post for topic '{topic}':\n{generated_post}")

def build_prompt(topic: str, examples: list) -> str:
    examples_str = ""
    for i, example in enumerate(examples, 1):
        examples_str += f"""
        <example-{i}>
            <topic>
            {example['topic']}
            </topic>

            <generated-post>
            {example['post']}
            </generated-post>
        </example-{i}>
        """

    prompt = f"""
        You are an expert social media manager, and you excel at crafting viral and highly engaging posts for X (formerly Twitter).

        Your task is to generate a post that is concise, impactful, and tailored to the topic provided by the user.
        Avoid using hashtags and lots of emojis (a few emojis are okay, but not too many).

        Keep the post short and focused, structure it in a clean, readable way, using line breaks and empty lines to enhance readability.

        Here's the topic provided by the user for which you need to generate a post:
        <topic>
        {topic}
        </topic>

        Here are some examples of topics and generated posts:
        <examples>
            {examples_str}
        </examples>

        Please use the tone, language, structure , and style of the examples provided above to generate a post that is engaging and relevant to the topic provided by the user.
        Don't use the content from the examples!
"""
    return prompt

def generate_post(topic: str)-> str:
    with open("post-examples.json", "r") as f:
        examples = json.load(f)

    prompt = build_prompt(topic, examples)

    response = client.chat.completions.create(
        model="gpt-4o",
        messages=[{"role": "user", "content": prompt}]
    )
    return response.choices[0].message.content
if __name__ == "__main__":
    main()
