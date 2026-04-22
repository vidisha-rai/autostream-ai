from rag import simple_retrieval
from tools import mock_lead_capture
from intent import classify_intent


class AutoStreamAgent:
    def __init__(self, data):
        self.data = data
        self.state = {
            "name": None,
            "email": None,
            "platform": None,
            "lead_stage": False
        }

    def handle_input(self, user_input):

        user_input = user_input.strip()

        # 🔥 PRIORITY: Lead flow (DO NOT RUN INTENT HERE)
        if self.state["lead_stage"]:

            # Step 1: Name
            if not self.state["name"]:
                self.state["name"] = user_input
                return f"Nice to meet you, {user_input}! 😊\n\nWhat's your email?"

            # Step 2: Email
            elif not self.state["email"]:
                self.state["email"] = user_input
                return "Got it! 📩 And which platform do you create on? (YouTube, Instagram, etc.)"

            # Step 3: Platform → Capture lead
            elif not self.state["platform"]:
                self.state["platform"] = user_input

                mock_lead_capture(
                    self.state["name"],
                    self.state["email"],
                    self.state["platform"]
                )

                # Reset state
                self.state = {
                    "name": None,
                    "email": None,
                    "platform": None,
                    "lead_stage": False
                }

                return "You're all set! 🎉 Our team will reach out to you soon. Excited to have you onboard! 🚀"

        # 🧠 Normal conversation flow
        intent = classify_intent(user_input)

        # Greeting
        if intent == "greeting":
            return "Hey there! 👋 I can help you with pricing, features, or getting started with AutoStream. What would you like to know?"

        # Pricing / Inquiry
        elif intent == "inquiry":
            return simple_retrieval(user_input, self.data)

        # High Intent (user wants to buy)
        elif intent == "high_intent":
            self.state["lead_stage"] = True
            self.state["name"] = None
            self.state["email"] = None
            self.state["platform"] = None

            return "That’s awesome! 🚀 Let’s get you set up.\n\nWhat’s your name?"

        # Fallback
        else:
            return "I can help you with pricing, plans, or getting started 😊 Just let me know what you're looking for!"