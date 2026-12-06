"""
https://www.youtube.com/watch?v=uq7sbUlIDR8&t=420s
Deep learning framework. Replacement of Numpy.

pip install torch OR uv add torch

import torch
torch.cuda.is_available() # Detects whether a CUDA-capable NVIDIA GPU is detected and usable by PyTorch.
# torch.cuda.device_count()
# torch.cuda_device_name(0)

Tensors
# Tensors are multi-dimensional arrays used as the fundamental data structure in machine learning and 
#   deep learning libraries like PyTorch and TensorFlow.
#    Tensors can be moved onto GPUs and TPUs to execute massive parallel computations much faster than on 
#       a standard CPU.
#     Deep learning libraries track mathematical operations on tensors to automatically compute gradients 
#       for training neural networks.
# 0D Tensor (Scalar). A single number (e.g., 5).
# 1D Tensor (Vector). A list of numbers (e.g., [1, 2, 3]).
# 2D Tensor (Matrix). A grid of numbers with rows and columns (e.g., [[1, 2], [3, 4]]).
# 3D+ Tensor. Stacked matrices, commonly used to represent data like RGB images ([height, width, 
#   color_channels]) or video batches.

tensor = torch.Tensor([[1,2,3], [4,5,6]])
tensor * 5 # Multiplies values of array by 5
tensor.sum() # gives sum of all values in array
torch.ones((2,4)) # Creates array of 2 rows and 4 columns filled in with 1 for each value.
torch.rand((2,4)) # Creates 2 * 4 array with random numbers between 0 and 1 for each value.
tensor.shape
tensor.device
tensor.to('cuda') # Moves value to CUDA
tensor.cpu.numpy() 

device = 'cuda' if torch.cuda.is_available else 'cpu'
.to[device]
"""

"""
In PyTorch, requires_grad=True tells PyTorch to keep track of how a tensor affects a calculation so 
  it can later work out how sensitive the result is to that tensor. That sensitivity is called a gradient.

import torch

x = torch.tensor(3.0, requires_grad=True)
y = x ** 2

y.backward()   # Calculate how sensitive y is to x
print(x.grad)  # tensor(6.)

At x = 3, a tiny increase in x makes y increase by roughly six times as much. That’s what the 
  gradient of 6 means. PyTorch calculates it when you call backward().

Training a model - Trainable weights usually already have requires_grad=True. PyTorch calculates their 
  gradients, and the optimizer uses those gradients to update the weights.
Freezing layers during fine-tuning - Set requires_grad=False on the weights you want to keep fixed. 
  For example, you can freeze BERT’s base layers and train only the classifier.
Making predictions - Use with torch.no_grad(): around the prediction code to skip gradient tracking 
  for that calculation.
  
During evaluation or validation, wrap your code in with torch.no_grad(): instead of manually 
  toggling requires_grad on every tensor. This temporarily disables gradient tracking for all operations 
  inside the block, reducing memory usage and speeding up computation.
"""

"""
import torch
import torch.nn as nn
import torch.nn.functional as F
import torch.optim as optim
from torch.utils.data import DataLoader, TensorDataset

# Datasets
from sklearn.datasets import load_breat_cancer
from sklearn.model_selection import train_test_split
from sklearn.preprocessing import StandardScaler

X, y = load_breast_cancer(return_X_y=True) # Creates array of data.
X_train, X_test, y_train, y_test = train_test_split(X, y, test_size=0.2) # Uses only 20% of data for testing.

scaler = StandardScaler()

# methods to scale numerical data so that different features are on a comparable scale.
# scaler.fit_transform()
# This method performs two operations:
# - fit() – Examines the data and learns the statistics needed to scale it.
# - transform() – Uses those statistics to convert the original values into scaled values.
# 
# scaler.transform()
# This method scales new data using the information the scaler has already learned. 
#   It does not recalculate the minimum or maximum.
# 
# The model should not learn anything from the testing data before being evaluated. Doing so 
#   could introduce a problem known as data leakage, which can make a model appear to perform 
#   better than it actually does.
# 
# Think of a scaler as a teacher establishing grading rules.
# - fit() – Establish the grading rules.
# - transform() – Grade assignments using those rules.
# - fit_transform() – Establish the rules and grade the assignments in one step.

X_train_scaled = scaler.fit_transform(X_train)
X_test_scaled = scaler.transform(X_train)

X_train_scaled_tensor.shape # Displays shape of dataset.

# Prepare the data so that the model can work with it correctly:
# torch.from_numpy() - Converts a NumPy array into a PyTorch tensor. - Change the container holding my data.
# .unsqueeze(1) - Adds an extra dimension at position 1 of the tensor. - Add an extra dimension to my data.

X_train_scaled_tensor = torch.from_numpy(X_train_scaled).float()
X_test_scaled_tensor = torch.from_numpy(X_test_scaled).float()
y_train_tensor = torch.from_numpy(y_train).float().unsqueeze(1)
y_test_tensor = torch.from_numpy(y_test).float().unsqueeze(1)

train_dataset = TensorDataset(X_tran_scaled_tensor, y_train_tensor)
train_loader = DataLoader(train_dataset, batch_size=32, shuffle=True) 
# Deliveres data to the model in groups of 32 entries at a time, in a randomized order.
# An epoch is one complete pass through the training dataset.
# The model is learning during training, whereas during testing we are simply evaluating its performance.

# Define Neural Netork:
class BCNet(nn.Module):

    def __init__(self):
        super(BCNet, self).__init__()   # Initializes the parent PyTorch class.

        self.fcl = nn.Linear(30, 64)    #fcl = fully connected layer
        self.fc2 = nn.Linear(64, 32)    # Receives 64 values and produces 32 output values.
        self.fc3 = nn.Linear(32, 1)

    def forward(self, x):               # Defines how data travels through the neural network.
        x = F.relu(self.fcl(x))         # Replaces negative values with zero and introduces nonlinearity.
        x = F.relu(self.fc2(x))
        x = F.sigmoid(self.fc3(x))      # Converts the final output into a value between 0 and 1.

        return x

model = BCNet()                         # Creates an instance of your neural network.

criterion = nn.BCELoss()                # Binary Cross-Entropy Loss. Measures how wrong the predictions are for a binary classification problem.
optimizer = optim.Adam(model.parameters(), lr = 0.001) 
                                        # optim.Adam()	An algorithm that adjusts the model's weights to reduce errors.
                                        # model.parameters()  Retrieves the model's parameters, including its weights and biases.
                                        # lr=0.001  Learning rate. Controls the size of the adjustments made during training.

epochs = 20                             # he model will go through the entire training dataset 20 times.

# The training loop:
for epoch in range(epochs):             # Places the model in training mode.
    model.train()
    running_loss = 0.0                  # Resets the accumulated loss for the current epoch.

    for x_batch, y_batch in train_loader:   # Retrieves the next batch of up to 32 training entries and their expected results.
        optimizer.zero_grad()           # Clears gradients from the previous batch.

        preds = model(x_batch)          # Makes predictions for the current batch.
        loss = criterion(preds, y_batch)    # Compares the predictions against the correct answers.

        loss.backward()                 # Calculates how each trainable parameter contributed to the error. 
        optimizer.step()                # Updates the model's parameters using the calculated gradients.

        running_loss += loss.item()     # Adds the current batch's loss to the accumulated loss.

    print(f'Epock {epoch+1}: Loss was {running_loss /len(train_loader)}')   # Returns the number of batches in one epoch.

# Evaluating the model:
with torch.no_grad():                   # Disables gradient tracking because we are not training the model anymore.
    model.eval()                        # Switches the model to evaluation mode.

    preds = model(X_test_scaled_tensor) # Makes predictions using the testing dataset.
    loss = criterion(preds, y_test_tensor).item()   # Calculates the error on the testing dataset.

    accuracy = ((preds >= 0.5) == y_test_tensor).float().mean().item()
    # Converts probability scores into binary predictions.
    # Calculates the average, representing the proportion of correct predictions.
    # Converts the resulting single-value tensor into a regular Python number.

accuracy
"""