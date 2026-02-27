from safety import is_emergency, is_dosage_query
from llm_client import generate_response

def process_query(user_query: str, conversation_history=None) -> str:
    """
    Processes the user query with optional conversation history
    """
    if is_emergency(user_query):
        return (
            "⚠️ This may be a medical emergency. "
            "Please contact emergency services immediately."
        )

    if is_dosage_query(user_query):
        user_query += (
            "\nThe user is asking about dosage. "
            "Do not provide exact dosage. Give general safety advice "
            "and recommend consulting a doctor."
        )

    # Build multi-turn context (last 5 messages)
    prompt = ""
    if conversation_history:
        for turn in conversation_history[-5:]:
            prompt += f"User: {turn['user']}\nBot: {turn['bot']}\n"

    prompt += f"User: {user_query}\nBot:"
    return generate_response(prompt)