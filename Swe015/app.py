from fastapi import FastAPI, HTTPException
from fastapi.staticfiles import StaticFiles
from fastapi.responses import FileResponse
from pydantic import BaseModel
import os
import joblib
from transformers import pipeline
import warnings

from response_generator import generate_response

warnings.filterwarnings("ignore")

app = FastAPI(title="Intelligent Customer Support Chatbot")

# --- 1. Load Baseline Model ---
try:
    vectorizer = joblib.load('baseline_vectorizer.pkl')
    baseline_model = joblib.load('baseline_model.pkl')
    print("Baseline model loaded.")
except Exception as e:
    print(f"Failed to load baseline: {e}")
    baseline_model = None

# We use a zero-shot classification pipeline powered by DistilBART (A modern Transformer)
try:
    print("Loading Advanced Transformer (DistilBART)...")
    transformer_pipeline = pipeline(
        "zero-shot-classification", 
        model="valhalla/distilbart-mnli-12-3", 
        framework="pt"
    )
    print("Transformer model loaded successfully!")
except Exception as e:
    print(f"Could not load Transformer: {e}")
    transformer_pipeline = None

class ChatRequest(BaseModel):
    message: str
    use_advanced: bool = False

class ChatResponse(BaseModel):
    intent: str
    confidence: float
    top_intents: list[dict]
    response: str
    model_used: str

LABELS_MAP = {
    "asking to cancel a subscription": "Cancel Subscription",
    "asking to track an order or package": "Order Tracking",
    "getting a refund or money back": "Refund",
    "asking for technical support because of a bug or app crash": "Technical Support",
    "asking to reset a password or recover account access": "Password Reset / Account Access",
    "asking about billing, invoice, or credit card": "Billing"
}

@app.post("/api/chat", response_model=ChatResponse)
async def chat_endpoint(req: ChatRequest):
    user_text = req.message
    use_advanced = req.use_advanced
    
    top_intents = []
    intent = "Unknown"
    confidence = 0.0
    model_used = ""
    
    if use_advanced and transformer_pipeline:
        model_used = "transformer"
        
        # Softmax distribution perfectly highlights the correct intent without logit bugs
        result = transformer_pipeline(
            user_text, 
            candidate_labels=list(LABELS_MAP.keys()),
            hypothesis_template="This example is about a customer {}."
        )
        
        # Extract Top 3
        for i in range(min(3, len(result['labels']))):
            raw_label = result['labels'][i]
            mapped_intent = LABELS_MAP[raw_label]
            top_intents.append({
                "intent": mapped_intent,
                "score": float(result['scores'][i])
            })
            
        intent = top_intents[0]["intent"]
        confidence = top_intents[0]["score"]
        
        # Adjust threshold for softmax
        if confidence < 0.25:
             intent = "Unknown"
             
    elif baseline_model:
        model_used = "baseline"
        vec_text = vectorizer.transform([user_text])
        probs = baseline_model.predict_proba(vec_text)[0]
        classes = baseline_model.classes_
        
        prob_class_pairs = list(zip(classes, probs))
        prob_class_pairs.sort(key=lambda x: x[1], reverse=True)
        
        for i in range(min(3, len(prob_class_pairs))):
            top_intents.append({
                "intent": prob_class_pairs[i][0],
                "score": float(prob_class_pairs[i][1])
            })
            
        intent = top_intents[0]["intent"]
        confidence = top_intents[0]["score"]
        
        if confidence < 0.35:
            intent = "Unknown"
    else:
        raise HTTPException(status_code=500, detail="No models available.")
        
    bot_response = generate_response(intent, user_text)
    
    return ChatResponse(
        intent=intent,
        confidence=confidence,
        top_intents=top_intents,
        response=bot_response,
        model_used=model_used
    )

# Mount frontend files
app.mount("/static", StaticFiles(directory="static"), name="static")

@app.get("/")
def read_root():
    return FileResponse("static/index.html")

if __name__ == "__main__":
    import uvicorn
    uvicorn.run(app, host="127.0.0.1", port=8000)
