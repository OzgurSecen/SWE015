import pandas as pd
from sklearn.model_selection import train_test_split
from sklearn.feature_extraction.text import TfidfVectorizer
from sklearn.linear_model import LogisticRegression
from sklearn.metrics import classification_report, accuracy_score
import joblib

def main():
    print("Loading dataset...")
    df = pd.read_csv("customer_support_data.csv")
    
    # Split into train/test
    X_train, X_test, y_train, y_test = train_test_split(df['Text'], df['Intent'], test_size=0.2, random_state=42)
    
    print("Vectorizing text using TF-IDF...")
    vectorizer = TfidfVectorizer(ngram_range=(1, 2), max_features=5000)
    X_train_vec = vectorizer.fit_transform(X_train)
    X_test_vec = vectorizer.transform(X_test)
    
    print("Training Logistic Regression baseline...")
    model = LogisticRegression(max_iter=1000)
    model.fit(X_train_vec, y_train)
    
    print("Evaluating model...")
    y_pred = model.predict(X_test_vec)
    acc = accuracy_score(y_test, y_pred)
    report = classification_report(y_test, y_pred)
    
    print(f"\nBaseline Accuracy: {acc:.4f}")
    print("\nClassification Report:")
    print(report)
    
    # Save the baseline model for comparison or fallback
    joblib.dump(vectorizer, 'baseline_vectorizer.pkl')
    joblib.dump(model, 'baseline_model.pkl')
    
    with open('baseline_metrics.txt', 'w') as f:
        f.write(f"Baseline Accuracy: {acc:.4f}\n")
        f.write(report)
        
    print("Baseline model and metrics saved.")

if __name__ == "__main__":
    main()
