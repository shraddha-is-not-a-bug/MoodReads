import os
from huggingface_hub import InferenceClient

client = InferenceClient(
    provider="hf-inference",
    api_key=os.environ["HF_TOKEN"],
)

result = client.text_classification(
    "I was feeling low and tired before starting this book",
    model="j-hartmann/emotion-english-distilroberta-base",
)

print(result)

# Get just the top emotion
top_emotion = result[0].label
print(f"Detected mood: {top_emotion}")