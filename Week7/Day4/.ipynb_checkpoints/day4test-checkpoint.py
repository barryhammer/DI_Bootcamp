import torch
import evaluate
from accelerate import Accelerator
from datasets import Dataset
from transformers import AutoModelForSequenceClassification, AutoTokenizer

# datasets: provide the text and the known answers.
# This model uses 0 for negative and 1 for positive.
examples = Dataset.from_dict({
    "text": ["I loved this movie!", "This movie was terrible."],
    "label": [1, 0],
})

# transformers: load a model already trained for sentiment classification.
model_name = "distilbert/distilbert-base-uncased-finetuned-sst-2-english"
tokenizer = AutoTokenizer.from_pretrained(model_name)
model = AutoModelForSequenceClassification.from_pretrained(model_name)

# accelerate: choose a device and place the model there.
accelerator = Accelerator()
model = accelerator.prepare(model)
model.eval()

# transformers turns text into tensors for PyTorch.
# Convert the text column to a Python list before tokenizing it.
texts = list(examples["text"])
inputs = tokenizer(texts, padding=True, return_tensors="pt")
inputs = inputs.to(accelerator.device)

# torch: run inference and pick the highest-scoring label for each sentence.
with torch.inference_mode():
    logits = model(**inputs).logits
    predictions = logits.argmax(dim=-1).cpu().tolist()

# evaluate: compare the predicted labels with the known labels.
accuracy = evaluate.load("accuracy")
# Convert the label column to a Python list of integers.
references = list(examples["label"])
print(accuracy.compute(predictions=predictions, references=references))