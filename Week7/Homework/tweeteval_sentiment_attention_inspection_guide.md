# Mini Project: 3-Class Sentiment Analysis & Attention Inspection (`tweet_eval`)

## Overview
In this lab, you will fine-tune `distilbert-base-uncased` on the `tweet_eval` (`sentiment`) dataset, evaluate model calibration using confidence score histograms, and inspect last-layer self-attention weights from the `[CLS]` token.

### Environment Setup
```bash
pip install -q torch transformers datasets accelerate evaluate scikit-learn matplotlib seaborn
```

---

## 1. Data Loading & Inspection
- Load the `tweet_eval` dataset (`sentiment` configuration) via `datasets.load_dataset`.
- Print dataset splits and class distribution. Confirm there are 3 labels (`0: negative`, `1: neutral`, `2: positive`).
- Save two example tweets per label for later visualization.

```python
from collections import Counter
from datasets import load_dataset

# 1. Load dataset
dataset = load_dataset("tweet_eval", "sentiment")
print("Dataset Splits:", dataset)

# 2. Check label names and class distribution
label_names = dataset["train"].features["label"].names
print("Label Mapping:", {i: name for i, name in enumerate(label_names)})

for split in ["train", "validation", "test"]:
    counts = Counter(dataset[split]["label"])
    dist = {label_names[k]: v for k, v in sorted(counts.items())}
    print(f"{split.capitalize()} class distribution:", dist)

# 3. Save two example tweets per label from the test split
saved_examples = {}
for label_id, label_name in enumerate(label_names):
    subset = dataset["test"].filter(lambda x: x["label"] == label_id)
    saved_examples[label_name] = [subset[0]["text"], subset[1]["text"]]

for label_name, examples in saved_examples.items():
    print(f"\n--- {label_name.upper()} EXAMPLES ---")
    for ex in examples:
        print("-", ex)
```

---

## 2. Tokenization Pipeline
- Initialize `AutoTokenizer` with `distilbert-base-uncased`.
- Create a preprocessing function that:
  - Truncates/pads tweets to `128` tokens.
  - Returns `input_ids`, `attention_mask`, and `labels`.
- Map the dataset with `batched=True`, shuffle, then apply `set_format("torch")`.

```python
from transformers import AutoTokenizer

MODEL_NAME = "distilbert-base-uncased"
MAX_LENGTH = 128

tokenizer = AutoTokenizer.from_pretrained(MODEL_NAME)

def preprocess_function(batch):
    tokenized = tokenizer(
        batch["text"],
        truncation=True,
        padding="max_length",
        max_length=MAX_LENGTH,
    )
    tokenized["labels"] = batch["label"]
    return tokenized

encoded_dataset = dataset.map(
    preprocess_function,
    batched=True,
    remove_columns=["text", "label"],
)

# Shuffle splits and format as PyTorch tensors
train_ds = encoded_dataset["train"].shuffle(seed=42)
val_ds = encoded_dataset["validation"].shuffle(seed=42)
test_ds = encoded_dataset["test"]

train_ds.set_format("torch")
val_ds.set_format("torch")
test_ds.set_format("torch")
```

---

## 3. Fine-Tuning Setup
- Load `AutoModelForSequenceClassification` with `3` labels.
- Configure `TrainingArguments` (`epochs=3`, `batch_size=32`, `lr=5e-5`, `weight_decay=0.01`).
- Implement `Trainer` with the preprocessed dataset and a `compute_metrics` function returning **accuracy** and **macro F1**.
- Train and save the best checkpoint (`load_best_model_at_end=True`).

```python
import numpy as np
import evaluate
from transformers import AutoModelForSequenceClassification, TrainingArguments, Trainer

accuracy_metric = evaluate.load("accuracy")
f1_metric = evaluate.load("f1")

def compute_metrics(eval_pred):
    logits, labels = eval_pred
    predictions = np.argmax(logits, axis=-1)
    acc = accuracy_metric.compute(predictions=predictions, references=labels)["accuracy"]
    macro_f1 = f1_metric.compute(
        predictions=predictions, references=labels, average="macro"
    )["f1"]
    return {"accuracy": acc, "macro_f1": macro_f1}

model = AutoModelForSequenceClassification.from_pretrained(
    MODEL_NAME,
    num_labels=3,
    id2label={0: "negative", 1: "neutral", 2: "positive"},
    label2id={"negative": 0, "neutral": 1, "positive": 2},
)

training_args = TrainingArguments(
    output_dir="./distilbert-tweeteval",
    num_train_epochs=3,
    per_device_train_batch_size=32,
    per_device_eval_batch_size=32,
    learning_rate=5e-5,
    weight_decay=0.01,
    eval_strategy="epoch",
    save_strategy="epoch",
    load_best_model_at_end=True,
    metric_for_best_model="macro_f1",
    logging_steps=100,
    report_to="none",
)

trainer = Trainer(
    model=model,
    args=training_args,
    train_dataset=train_ds,
    eval_dataset=val_ds,
    compute_metrics=compute_metrics,
)

trainer.train()
trainer.save_model("./distilbert-tweeteval-best")
```

---

## 4. Evaluation & Calibration
- Evaluate on the validation split; log accuracy and macro F1.
- Collect the softmax scores for predicted classes on the test split.
- Plot a histogram of confidence scores (bins of `0.1`). Comment on over/under-confidence trends.

```python
import torch
import torch.nn.functional as F
import matplotlib.pyplot as plt

# 1. Evaluate on validation split
val_results = trainer.evaluate(val_ds)
print("Validation Metrics:", val_results)

# 2. Predict on test split and compute softmax confidence scores
test_output = trainer.predict(test_ds)
logits = torch.tensor(test_output.predictions)
probs = F.softmax(logits, dim=-1)

confidences, pred_classes = torch.max(probs, dim=-1)
confidences = confidences.numpy()

# 3. Plot histogram of confidence scores (bins of 0.1)
bins = np.arange(0.3, 1.05, 0.1)  # 3-class minimum max-probability is 0.333
plt.figure(figsize=(8, 4))
plt.hist(confidences, bins=bins, edgecolor="black", alpha=0.8)
plt.title("Test Set Prediction Confidence Distribution (Softmax Max Probability)")
plt.xlabel("Confidence Score")
plt.ylabel("Number of Tweets")
plt.xticks(np.round(bins, 1))
plt.grid(axis="y", linestyle="--", alpha=0.5)
plt.show()
```

### Calibration Notes (Template)
- **Over-confidence trend:** Fine-tuned transformers frequently push softmax probabilities into the `0.8–1.0` bin even on ambiguous or sarcastic tweets. Compare the average confidence against actual test accuracy to verify whether the model is over-confident.
- **Under-confidence / ambiguity:** Predictions clustering in the `0.4–0.6` range typically correspond to boundary cases between `neutral` and mild `positive`/`negative` sentiment.

---

## 5. Attention Inspection
- Pick one of the saved example tweets.
- Pass it through the base `AutoModel` (or `model.distilbert`) with `output_attentions=True` to grab the last-layer attention weights.
- Average across attention heads, then visualize the attention directed from `[CLS]` to each token.
- Document insights on which words drive the prediction.

```python
import seaborn as sns

# Pick one saved example tweet (e.g., first negative tweet)
sample_tweet = saved_examples["negative"][0]
print("Inspecting Tweet:", sample_tweet)

device = model.device
inputs = tokenizer(sample_tweet, return_tensors="pt").to(device)
tokens = tokenizer.convert_ids_to_tokens(inputs["input_ids"][0])

# Pass through base DistilBERT encoder with output_attentions=True
base_encoder = model.distilbert
base_encoder.eval()

with torch.no_grad():
    outputs = base_encoder(**inputs, output_attentions=True)

# outputs.attentions is a tuple of layers: each tensor has shape (batch, num_heads, seq_len, seq_len)
last_layer_attn = outputs.attentions[-1][0]          # shape: (num_heads, seq_len, seq_len)
avg_attn = last_layer_attn.mean(dim=0)               # shape: (seq_len, seq_len)

# Extract attention directed FROM [CLS] (index 0) TO all tokens
cls_to_tokens = avg_attn[0].cpu().numpy()

# Plot bar chart of [CLS] -> token attention weights
plt.figure(figsize=(10, 4))
sns.barplot(x=list(range(len(tokens))), y=cls_to_tokens, palette="viridis")
plt.xticks(ticks=list(range(len(tokens))), labels=tokens, rotation=45, ha="right")
plt.title(f"Last-Layer Mean Attention from [CLS] Token\nTweet: \"{sample_tweet}\"")
plt.ylabel("Attention Weight")
plt.xlabel("Tokens")
plt.tight_layout()
plt.show()
```

### Attention Insights (Template)
- **Key Sentiment Drivers:** Check which non-special tokens receive the highest `[CLS]` attention weights (excluding `[CLS]` and `[SEP]` self-attention spikes). For example, strong adjectives, negation words (`not`, `never`), or sentiment-heavy nouns/verbs typically dominate the `[CLS]` aggregation in the final layer.
- **Limitations:** Last-layer attention provides a helpful heuristic for token salience, though earlier layers also mix contextual representations across adjacent subwords.