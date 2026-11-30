# Week 7 Day 1 Daily Challenge

## 1. What are the roles of query, key, and value in the attention mechanism?

The model compares a token’s **query** with the available **keys** to calculate attention weights. It then uses those weights to blend the corresponding **values**. A higher weight means that token’s value contributes more to the result.

## 2. Why do we use a scaling factor in the dot-product attention?

When the **query** and **key** vectors have more numbers, their **dot-product** scores can vary a lot more. We divide the scores by the square root of the vector size so **softmax** is less likely to give one token nearly all the attention, which would make the weights harder to adjust during training.

## 3. How does self-attention differ from traditional sequence models like RNNs?

An RNN reads tokens one at a time and passes a running summary from one step to the next. With self-attention, each token can look directly at relevant tokens, so in “The dog that ran across the yard barked,” **barked** can draw information directly from **dog**. Self-attention can also process all token positions in a layer in parallel during training, while an RNN has to wait for each previous step.

## 4. Performance analysis
Assuming the other model is an RNN, the custom attention classifier can connect relevant words directly, even when they’re far apart. An RNN processes tokens in order and has to carry earlier information forward. The trade-off is that full self-attention compares every token with every other token, so its memory use grows quickly with longer inputs.

One improvement I’d try is **adding positional embeddings** if the custom classifier has no position information. This would help it distinguish sentences with the same words in a different order, like “The dog chased the cat” and “The cat chased the dog.”S