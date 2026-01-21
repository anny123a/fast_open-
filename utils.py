import cohere

co = cohere.ClientV2(api_key="MLSaYWFfdQiJquo4se7iOVpZDBBNRpuBSlqji3KZ")

def generate_description(input_text):
    response = co.chat(
        model="command-a-03-2025",  # ✅ REQUIRED MODEL
        messages=[
            {
                "role": "system",
                "content": (
                    "You are a Product Description Generator. "
                    "Generate a multi-paragraph rich text product description with emojis."
                )
            },
            {
                "role": "user",
                "content": input_text
            }
        ],
        temperature=0.7,
        max_tokens=400
    )

    return response.message.content[0].text