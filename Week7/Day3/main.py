from datasets import load_dataset
from sklearn.metrics import accuracy_score, roc_auc_score
from torch.utils.data import DataLoader
import torch
from transformers import BertForSequenceClassification, BertTokenizer
import random
import numpy as np


# 1. Initialize the tokenizer for our chosen model
MODEL_NAME = "bert-base-uncased"
SEED = 555
MAX_LEN = 128   # maximum sequence length for each example
BATCH_SIZE = 16 # Define how many examples per batch
EPOCHS = 3
LEARNING_RATE = 2e-5


def create_data_loaders():
    # Load IMDB (train + test splits)
    # This downloads the dataset and returns a DatasetDict with two keys: 'train' and 'test'.
    raw_ds = load_dataset("stanfordnlp/imdb")
    # => DatasetDict({
    #      train: Dataset(25000 examples),  # 25k training reviews
    #      test:  Dataset(25000 examples)   # 25k test reviews
    #    })
    tokenizer = BertTokenizer.from_pretrained(MODEL_NAME)

    # 2. Define a batched tokenization function
    #    - `batch["text"]` is a list of strings
    #    - We pad to `max_length`, truncate longer reviews, and return attention masks
    def tokenize_batch(batch):
        return tokenizer(
            batch["text"],
            padding="max_length",     # pad all sequences to MAX_LEN
            truncation=True,          # cut off sequences longer than MAX_LEN
            max_length=MAX_LEN        # enforce this maximum length
        )

    # 3. Apply tokenization to the entire DatasetDict
    #    - `batched=True` processes multiple examples at once for speed
    encoded_ds = raw_ds.map(tokenize_batch, batched=True)
    # 4. Convert to PyTorch tensors for use with DataLoader
    #    - Only keep the columns our model needs
    encoded_ds.set_format(          # instructs the datasets library to return PyTorch tensors for the specified columns when indexing the dataset.
        type="torch",
        columns=["input_ids",       # integer token indices representing subwords or words.
                 "attention_mask",  # tells the model which tokens are real (1) vs. padding (0).
                 "label"            # speeds up tokenization by processing many examples in parallel.
                 ],
    )
    # After this step, encoded_ds has the same splits (train, test) but each example now contains input_ids, 
    # attention_mask, and label in tensor form, ready for batching.

    # Create a DataLoader for training data
    train_loader = DataLoader(
        encoded_ds["train"],   # our tokenized training dataset
        batch_size=BATCH_SIZE, # number of samples per batch
        shuffle=True           # shuffle at each epoch for better generalization
    )
    # Create a DataLoader for test data
    test_loader = DataLoader(
        encoded_ds["test"],    # our tokenized test dataset
        batch_size=BATCH_SIZE, # same batch size for evaluation
        shuffle=False          # no need to shuffle test data
    )
    return train_loader, test_loader

    # Batching: Processes multiple examples at once, improving GPU utilization and training speed.
    # Shuffling: Randomizes the order of training samples each epoch, which helps prevent the model 
    # from overfitting to data order.
    # Iterable Interface: You can loop over train_loader or test_loader in your training loop; each 
    # iteration yields a batch dictionary with input_ids, attention_mask, and label tensors.

# 1. One epoch of training
def train_epoch(model, loader, optimizer, device):
    model.train()   # set model to training mode (enables dropout, etc.)
    total_loss = 0
    predictions, actual_labels = [], [] # to accumulate predicted labels and true labels

    for batch in loader:
        # Move inputs to the configured device
        labels = batch["label"].to(device)
        optimizer.zero_grad()   # clear previous gradients

        # Forward pass: compute loss and logits
        outputs = model(
            input_ids=batch["input_ids"].to(device),
            attention_mask=batch["attention_mask"].to(device),
            labels=labels,
        )

        outputs.loss.backward()     # backpropagate gradients
        optimizer.step()            # update model parameters

        total_loss += outputs.loss.item() * labels.size(0)  # accumulate training loss
        # Convert logits to predicted class indices
        predictions.extend(outputs.logits.argmax(dim=1).tolist())
        actual_labels.extend(labels.tolist())

    avg_loss = total_loss / len(loader.dataset)             # average loss per batch
    accuracy = accuracy_score(actual_labels, predictions)
    return avg_loss, accuracy

# 2. One epoch of evaluation
def eval_epoch(model, loader, device):
    model.eval()    # set model to evaluation mode (disables dropout)
    total_loss = 0
    predictions, actual_labels, positive_probs = [], [], [] # track labels and probabilities

    with torch.no_grad():                                   # no gradient computation during evaluation
        for batch in loader:
            labels = batch["label"].to(device)

            outputs = model(
                input_ids=batch["input_ids"].to(device),
                attention_mask=batch["attention_mask"].to(device),
                labels=labels,
            )

            total_loss += outputs.loss.item() * labels.size(0)
            # Softmax to get probabilities, take probability of positive class
            predictions.extend(outputs.logits.argmax(dim=1).tolist())
            actual_labels.extend(labels.tolist())   # measure of ranking quality
            positive_probs.extend(outputs.logits.softmax(dim=1)[:, 1].tolist())

    avg_loss = total_loss / len(loader.dataset)
    accuracy = accuracy_score(actual_labels, predictions)
    auc = roc_auc_score(actual_labels, positive_probs)
    return avg_loss, accuracy, auc

    """
    model.train()** vs. ****model.eval()**: toggles layers like dropout and batch-norm between training 
    and evaluation behavior.
    Gradient flow: during training, we zero gradients, do a forward pass to compute loss, backpropagate 
    (loss.backward()), and update weights (optimizer.step()). In evaluation, we skip gradient steps for 
    efficiency.
    Metrics:
        Loss: average cross-entropy loss over batches, indicating how well predictions match labels.
        Accuracy: fraction of correctly predicted labels.
        AUC (Area Under ROC Curve): captures the model’s ability to rank positive examples higher than 
        negative ones, robust to class imbalance.

    By separating training and evaluation logic, we ensure correct behavior (e.g., no dropout at test time) 
    and gather meaningful metrics to track progress and prevent overfitting.
    """

def main():
    random.seed(SEED)
    np.random.seed(SEED)
    torch.manual_seed(SEED)

    device = torch.device("cuda" if torch.cuda.is_available() else "cpu")
    print(f"Using device: {device}")

    train_loader, test_loader = create_data_loaders()
    # 1. Load a BERT model pre-trained on general text,
    #    adding a classification head on top with `num_labels` outputs.
    
    model = BertForSequenceClassification.from_pretrained(
        # Number of labels for our classification task (2: negative, positive)
        MODEL_NAME, num_labels=2    # e.g., "bert-base-uncased"
    ).to(device)

    # 2. Set up the AdamW optimizer:
    #    - A variant of Adam with correct weight decay implementation,
    #      which helps regularize large models.
    #    - We use a small learning rate because the model is already trained;
    #      we only need subtle adjustments (``2e-5`` is common).
    optimizer = torch.optim.AdamW(
        model.parameters(),
        lr=LEARNING_RATE,  # Fine-tuning learning rate (2e-5)
        weight_decay=1e-2,  # Decoupled weight decay
    )

    """
    BertForSequenceClassification: includes the full BERT encoder plus a linear layer on top for classification.
    from_pretrained: downloads the model weights trained on huge corpora (BooksCorpus, Wikipedia), giving us 
        strong initial language understanding.
    AdamW: the go-to optimizer for Transformers; it decouples weight decay from gradient updates, improving 
        generalization.
    Learning rate (lr=2e-5****): significantly lower than training from scratch; prevents large weight updates 
        that could disrupt the pre-trained representations.
    Weight decay (1e-2****): penalizes large weights, acting as regularization to reduce overfitting on our 
        smaller dataset.
    """

    for epoch in range(1, EPOCHS + 1):
        # 1. Train for one full pass through the training data
        train_loss, train_acc = train_epoch(model, train_loader, optimizer, device)
        # 2. Evaluate on test data
        test_loss, test_acc, test_auc = eval_epoch(model, test_loader, device)

        # 3. Log the results for monitoring
        print(
            f"Epoch {epoch} | "
            f"Train loss {train_loss:.3f}, accuracy {train_acc:.3f} | "
            f"Test loss {test_loss:.3f}, accuracy {test_acc:.3f}, "
            f"AUC {test_auc:.3f}"
        )

        """
        Epochs: Each iteration (epoch) represents one complete pass through the training set.
        train_epoch: returns the average loss (how well the model fits the training data) and accuracy on that pass.
        eval_epoch: returns the loss, accuracy, and AUC on unseen (test or validation) data, indicating 
            generalization.
        Logging: Printing after each epoch helps you track training dynamics—watch for when validation accuracy 
            plateaus or starts to decrease (a sign of overfitting).

        By examining these metrics epoch by epoch, you can decide when to stop training, adjust learning rates, 
            or switch to early stopping for optimal performance.
        """

if __name__ == "__main__":
    main()