import random

def generate_response(intent, user_text):
    # Rule-based dynamic response generation for high variety
    responses = {
        "Refund": [
            "We are sorry you were not satisfied. We can process a refund for you.",
            "I understand you'd like your money back. I have initiated the refund process.",
            "No problem, I can help you with a return and refund. Please provide your order details.",
            "I apologize for the inconvenience. Your refund request is being reviewed.",
            "We've received your refund request. It will be credited to your original payment method in 3-5 days."
        ],
        "Order Tracking": [
            "We can certainly help you track your order. Let me check the system...",
            "Your package is currently in transit. You can expect it soon!",
            "I'm checking the delivery status for you right now.",
            "It looks like your order has been dispatched from our warehouse.",
            "Delays can happen, but your package is on its way. Please allow 1-2 more days."
        ],
        "Technical Support": [
            "I understand you are facing a technical issue. Let's fix this together.",
            "Sorry to hear the app isn't working as expected! Have you tried restarting it?",
            "Our engineering team has been notified of this technical glitch. We'll sort it out.",
            "Let's reset your settings to see if it resolves the error.",
            "I can absolutely help you troubleshoot this problem."
        ],
        "Password Reset / Account Access": [
            "I can help you reset your password. Please check your email for a reset link.",
            "Account access issues are frustrating! Let's get your account unlocked.",
            "To reset your login details, I will send a verification code to your phone.",
            "I've initiated a password reset for you. Follow the instructions sent to you.",
            "No worries, let's recover your account immediately."
        ],
        "Billing": [
            "We are happy to help you with your billing inquiry.",
            "Let me pull up your account statement to see what happened.",
            "I see a question regarding your recent invoice. I can clarify that for you.",
            "We can definitely update your payment method or review that charge.",
            "There seems to be a misunderstanding with the bill, let me correct it."
        ],
        "Cancel Subscription": [
            "It's sad to see you go. I can guide you through the cancellation process.",
            "Are you sure you want to leave? We can pause your subscription instead.",
            "I have started the process to deactivate your monthly plan.",
            "Your subscription has been marked for cancellation at the end of the billing period.",
            "No worries, you will not be charged again. Cancellation is in progress."
        ],
        "Unknown": [
            "I'm not quite sure I understand. Could you rephrase that?",
            "Can you tell me a little more about what you need?",
            "I'm here to help, but I didn't catch that. Do you need help with an order, billing, or technical support?"
        ]
    }
    
    # Pick a random variation for the detected intent
    intent_responses = responses.get(intent, responses["Unknown"])
    chosen_response = random.choice(intent_responses)
    
    # Add some dynamic text mapping to feel alive
    if "late" in user_text.lower():
        chosen_response = "(Detected urgency) " + chosen_response
    
    return chosen_response

# Test
if __name__ == "__main__":
    print(generate_response("Refund", "Give me my money back"))
