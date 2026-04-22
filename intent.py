from dotenv import load_dotenv
load_dotenv()

from langchain_openai import ChatOpenAI

llm = ChatOpenAI(
    model="gpt-4o-mini",
    temperature=0
)

def classify_intent(user_input):
    try:
        prompt = f"""
        Classify the intent into one word:
        greeting, inquiry, high_intent

        Input: {user_input}
        """

        response = llm.invoke(prompt)
        return response.content.strip().lower()

    except:
        # fallback 
        text = user_input.lower()
        if "hi" in text or "hello" in text or "hey" in text:
            return "greeting"
        elif "price" in text or "pricing" in text:
            return "inquiry"
        elif "buy" in text or "want" in text:
            return "high_intent"
        return "unknown"