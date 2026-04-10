import pandas as pd
import torch
from sklearn.model_selection import train_test_split
from transformers import DistilBertTokenizer, DistilBertForSequenceClassification, Trainer, TrainingArguments
from datasets import Dataset

def compute_metrics(pred):
    labels = pred.label_ids
    preds = pred.predictions.argmax(-1)
    acc = (preds == labels).mean()
    return {"accuracy": acc}

def main():
    print("Loading data...")
    df = pd.read_csv("customer_support_data.csv")
    
    # Create Label Mapping
    unique_intents = df['Intent'].unique()
    label2id = {intent: i for i, intent in enumerate(unique_intents)}
    id2label = {i: intent for intent, i in label2id.items()}
    df['label'] = df['Intent'].map(label2id)
    
    # Split Dataset
    train_df, test_df = train_test_split(df, test_size=0.2, random_state=42)
    
    train_dataset = Dataset.from_pandas(train_df)
    test_dataset = Dataset.from_pandas(test_df)
    
    print("Loading tokenizer...")
    tokenizer = DistilBertTokenizer.from_pretrained('distilbert-base-uncased')
    
    def tokenize_function(examples):
        return tokenizer(examples['Text'], padding="max_length", truncation=True, max_length=64)
        
    print("Tokenizing data...")
    train_tokenized = train_dataset.map(tokenize_function, batched=True)
    test_tokenized = test_dataset.map(tokenize_function, batched=True)
    
    print("Initializing DistilBERT model...")
    model = DistilBertForSequenceClassification.from_pretrained(
        'distilbert-base-uncased', 
        num_labels=len(unique_intents),
        id2label=id2label,
        label2id=label2id
    )
    
    training_args = TrainingArguments(
        output_dir='./results',
        num_train_epochs=1,              # 1 epoch for quick demonstration
        per_device_train_batch_size=16,
        per_device_eval_batch_size=16,
        eval_strategy="epoch",
        logging_dir='./logs',
        logging_steps=10,
        learning_rate=2e-5,
        save_strategy="epoch",
        logging_strategy="epoch"
    )
    
    trainer = Trainer(
        model=model,
        args=training_args,
        train_dataset=train_tokenized,
        eval_dataset=test_tokenized,
        compute_metrics=compute_metrics
    )
    
    print("Starting training...")
    trainer.train()
    
    print("Evaluating...")
    eval_results = trainer.evaluate()
    print(f"Evaluation Results: {eval_results}")
    
    print("Saving model to ./tuned_transformer")
    model.save_pretrained("./tuned_transformer")
    tokenizer.save_pretrained("./tuned_transformer")

if __name__ == "__main__":
    main()
