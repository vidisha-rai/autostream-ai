def simple_retrieval(query, data):
    query = query.lower().strip()

    # 🔥 better matching
    if any(word in query for word in ["price", "pricing", "plan", "cost"]):
        basic = data["plans"]["basic"]
        pro = data["plans"]["pro"]

        return (
            "Sure! Here’s a quick breakdown of our plans 👇\n\n"
            f"🔹 Basic Plan – {basic['price']}\n"
            f"   • {basic['videos']}\n"
            f"   • {basic['resolution']} quality\n\n"
            f"🔸 Pro Plan – {pro['price']}\n"
            f"   • {pro['videos']}\n"
            f"   • {pro['resolution']} quality\n"
            f"   • AI captions included 🎯\n\n"
            "Let me know if you'd like help choosing one!"
        )

    elif "refund" in query:
        return "We offer refunds within the first 7 days. After that, refunds aren’t available."

    elif "support" in query:
        return "We provide 24/7 support for Pro users. I’ll be happy to help you anytime!"

    else:
        return "I can help you with pricing, features, or getting started 😊"