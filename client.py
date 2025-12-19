from transformers import pipeline
from collections import deque

# Load model once
chatbot = pipeline(
    "text2text-generation",
    model="google/flan-t5-base",
    max_length=80
)

# Store recent conversation (last 4 turns)
conversation_memory = deque(maxlen=4)

def generate_reply(sender, message):
    """
    Generate a Hinglish reply WITHOUT repeating.
    """

    # Add incoming message to memory
    conversation_memory.append(f"{sender}: {message}")

    # Build context
    context = "\n".join(conversation_memory)

    prompt = (
        "You are Shivam, a friendly Indian college student.\n"
        "You chat casually in Hinglish.\n"
        "Do NOT repeat the same reply again.\n"
        "Reply naturally based on context.\n\n"
        f"Conversation so far:\n{context}\n\n"
        "Shivam replies:"
    )

    result = chatbot(prompt)[0]["generated_text"].strip()

    # Safety cleanup
    bad_starts = [
        "Shivam replies",
        "Conversation",
        "Do not",
        "Reply"
    ]

    for bad in bad_starts:
        if result.lower().startswith(bad.lower()):
            result = result[len(bad):].strip(": ").strip()

    # Add reply to memory
    conversation_memory.append(f"Shivam: {result}")

    # Fallback if model fails
    if len(result) < 2:
        result = "Haan yaar, samajh gaya."

    return result
