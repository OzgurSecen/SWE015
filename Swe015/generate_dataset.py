import csv
import random

intents = {
    "Refund": [
        "I want a refund for my last order.",
        "How can I get my money back?",
        "Please cancel and refund.",
        "Your product is defective, refund me.",
        "I need a refund ASAP.",
        "Where is my refund?",
        "Can I return this and get a refund?",
        "I am not satisfied, want a refund.",
        "Refund my account please.",
        "I need my money returned.",
        "Give me a refund.",
        "I would like to request a refund for order {id}.",
        "The item was broken, I expect a full refund."
    ],
    "Order Tracking": [
        "Where is my order?",
        "Track my package.",
        "When will my item arrive?",
        "What is the status of order {id}?",
        "My delivery is late, where is it?",
        "Can you track my shipment?",
        "Is my order shipped yet?",
        "Tracking number {id} is not working.",
        "I haven't received my package.",
        "When is my delivery expected?",
        "Check order status.",
        "Where is the package I ordered?",
        "Delivery date for my order?"
    ],
    "Technical Support": [
        "My app keeps crashing.",
        "I'm getting an error code {id}.",
        "The website is down.",
        "The software doesn't open.",
        "I have a technical issue.",
        "The page is not loading.",
        "System is glitching.",
        "I need help with a bug.",
        "Technical error occurred."
    ],
    "Password Reset / Account Access": [
        "I forgot my password.",
        "I cannot log in.",
        "Please help me fix my account.",
        "How do I reset my account?",
        "My account is locked.",
        "How can I access my account?",
        "Reset password please.",
        "I lost my login details."
    ],
    "Billing": [
        "Why was I charged twice?",
        "I have a question about my invoice.",
        "My bill is incorrect.",
        "Update my credit card info.",
        "Where can I see my payment history?",
        "I got a mysterious charge.",
        "Can I change my billing address?",
        "I need a copy of my receipt.",
        "Payment failed, what do I do?",
        "My card was declined.",
        "Explain this charge on my statement.",
        "I want to update my payment method.",
        "Billing error on my account."
    ],
    "Cancel Subscription": [
        "I want to cancel my subscription.",
        "How do I unsubscribe?",
        "Please close my account.",
        "Cancel my membership.",
        "I no longer want this service.",
        "Stop billing me every month.",
        "Terminate my subscription please.",
        "I'm cancelling my account.",
        "How can I opt out?",
        "Deactivate my monthly plan.",
        "Cancel auto-renew.",
        "I wish to stop using your product.",
        "End my subscription now."
    ]
}

def generate_random_sentence(intent, base_sentence):
    # Add some noise/variants to make the dataset richer
    prefixes = ["Hi, ", "Hello. ", "Please tell me, ", "Hey! ", "Urgent: ", "", "", "Excuse me, ", "I need to know, "]
    postfixes = [" Thanks.", " Please help.", " ASAP.", "!!", ".", "...", "", ""]
    
    sentence = random.choice(prefixes) + base_sentence + random.choice(postfixes)
    
    if "{id}" in sentence:
        sentence = sentence.replace("{id}", str(random.randint(1000, 99999)))
        
    # random lowercasing to simulate real user text
    if random.random() < 0.2:
        sentence = sentence.lower()
        
    return sentence.strip()

data = []
# Generate 1500 samples (300 per intent)
for intent, templates in intents.items():
    for _ in range(300):
        template = random.choice(templates)
        text = generate_random_sentence(intent, template)
        data.append([text, intent])

# Shuffle dataset
random.shuffle(data)

with open('customer_support_data.csv', 'w', newline='', encoding='utf-8') as f:
    writer = csv.writer(f)
    writer.writerow(["Text", "Intent"])
    writer.writerows(data)

print(f"Generated {len(data)} training samples in customer_support_data.csv")
