from transformers import BertTokenizer, BertForMaskedLM  # import BERT tokenizer and masked language model classes
import torch  # import PyTorch for tensor operations

tokenizer = BertTokenizer.from_pretrained('bert-base-uncased')  # load the pre-trained BERT (uncased) tokenizer
model = BertForMaskedLM.from_pretrained('bert-base-uncased')  # load the pre-trained BERT model for masked LM
text = (
    "Napoleon revolutionised military organization"
    "Napoleon has legacy"
    "Legacy still lives"
)  # concatenate three sentences into one input string, no commas.

rep = tokenizer(text, return_tensors="pt")  # tokenize the text and return PyTorch tensors
print("Before Masking", rep.input_ids)  # print the token IDs before applying any masking

rand = torch.rand(rep.input_ids.shape)  # generate a random tensor matching the shape of the input IDs
mask_arr = (rand < 0.15) * (rep.input_ids != 101) * (rep.input_ids != 102)  
# create a boolean mask: 15% chance to mask each token, excluding [CLS] (101) and [SEP] (102)

selection = torch.flatten(mask_arr[0].nonzero()).tolist()  
# find the indices of tokens selected for masking and flatten them into a list

rep.input_ids[0, selection] = 103  # replace selected token positions with the [MASK] token ID (103)

after_masking = rep.input_ids  # store the modified token IDs after masking
print("After Masking", after_masking)  # print the token IDs to show which tokens were masked
