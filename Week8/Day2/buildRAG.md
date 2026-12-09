<!-- [comment](https://www.youtube.com/watch?v=f9uAG3AQGWM) -->

# How to Build RAG From Scratch in 50 Lines of Python 

## What is RAG?
**Retrieval-Augmented Generation (RAG)** is an AI technique that gives *large language models (LLMs)* access to external, up-to-date information before they generate an answer. Instead of relying solely on static training data — which can be outdated or lead to made-up answers ("hallucinations") — a RAG system looks up relevant facts from documents, databases, or the web first and uses them to ground its response.

- **Retrieval**: The system searches an external knowledge base (such as company files, PDFs, or a vector database) for text chunks relevant to your question.
- **Augmentation**: It combines those retrieved snippets with your original prompt to give the AI extra context.
- **Generation**: The LLM reads both your question and the retrieved context to write a more accurate, grounded answer—often citing the sources used.
  
## How RAG works
- **Question**: It accepts a question.
- **Search**: It looks through the chunks of the handbook. 
- **Top 3 chunks**: It picks out the top three chunks.
- **Prompt**: It puts chunks and answer in a prompt.
- **LLM answer**: It sends the answer to the user.

## Five steps to get a model running
- **Models**: Have an embedded model and chat model running locally.
- **Chunk**: Split document into small pieces ('chunks')
- **Embed**: Turn every chunk into a vector.
- **Search**: Find the chunk closes to the question.
- **Prompt**: Give those chunks to the LLM and get an answer.

<div style="page-break-after: always;"></div>

## Models
We need two models for this to work, an embedding model and a chat model. 
- An **embedding model** is a machine learning model that turns complex data—like text, images, or audio—into lists of numbers called embeddings (or vectors). These number lists capture the meaning and context of the data so computers can measure how similar two things are.
- A **chat model** is a language model designed to hold multi-turn conversations by taking a structured list of role-based messages (like system, user, and assistant) and generating a context-aware reply. Chat models are post-trained to follow instructions, maintain dialogue context, and follow safety guidelines.

### nomic-embed-text
This embedding model turns text into numbers to compare the meaning. The size is only 274MB. It supports flexible deployment through local tools like Ollama, Python libraries like Hugging Face, or the Nomic API.
https://ollama.com/library/nomic-embed-text

### qwen3:4b-instruct
This chat model reads the prompt and writes the answer. Although it has roughly 4 billion parameters, it only takes up 2.5 GB of space, allowing it to be used locally.

### Getting started
- Download ollama, a lightweight AI tool, and install Ollama. https://ollama.com/
- Use the following commands in your terminal to install ollama from ollama.com:
```python
ollama pull nomic-embed-text
ollama pull qwen3:4b-instruct
pip install requests numpy
```

> In your terminal, use `ollama list` to view the ollama packages downloaded.
> Run `ollama run qwen3:4b-instruct` in your terminal to verify qwen3 is running.Type `/bye` to exit.
> ![kwen](kwen.png)

Create `rag.py`.
Create a virtual space in your folder in your code editor.
- In the terminal for your folder, run:
```python
uv init .
uv add requests numpy
```

![uv](uv.png)

- Use the following code in rag.py:
```python
import requests            # Allows script to send HTTP requests (like GET and POST) to websites and APIs
import numpy               # Allows work with multi-dimensional arrays and mathematical functions
from pathlib import Path   # Gives you an object-oriented, cross-platform way to handle file and directory paths

OLLAMA = "http://localhost:11434" #Endpoint
EMBED_MODEL = "nomic-embed-text"
CHAT_MODEL = "qwen3:4b=instruct"

# Send request to embed model
def embed(texts):
    r = requests.post(f"{OLLAMA}/api/embed", json={"model": EMBED_MODEL, "input": texts})
    return np.array(r.json()["embeddings"])

# Send request to LLM
def ask_llm(prompt):
    r = requests.post(f"{OLLAMA}/api/chat", json={
        "model": CHAT_MODEL, "stream" = False, #stream = False means we get answers all at once.
        "messages": [{"role": "user", "content": prompt}],
    })
    return r.json()["message"]["content"]

# print(ask_llm("What is the capital of France?)) - You can run this question to verify LLM is working.
```
> Run `uv run .\rag.py` to run program locally.

<div style="page-break-after: always;"></div>

## Chunking
Create a folder in your file location called "docs". In docs, upload a file called `handbook.md`. This is the Markdown file this RAG will use.
```text
# Byte Bistro Employee Handbook

Byte Bistro is a small coffee shop and coworking cafe in Austin, Texas, founded in 2021 by Maria Okafor.

Opening hours are 7am to 9pm Monday to Friday, and 8am to 6pm on weekends. The cafe is closed on Thanksgiving and Christmas Day.

Every employee gets one free drink per shift and a 40% discount on food. Discounts do not apply to retail coffee beans.

The Wi-Fi network is called ByteGuest and the password changes every Monday. Staff can find the current password on the whiteboard behind the espresso machine.

Shift swaps must be posted in the #shifts Slack channel at least 48 hours before the shift. A manager has to approve every swap with a thumbs up emoji.

If the espresso machine breaks, do not try to fix it yourself. Call our repair partner, Hank's Espresso Repair, at 512-555-0199. Hank usually arrives within two hours.

Employees accrue 1 hour of paid time off for every 25 hours worked. PTO requests go to the shift manager at least two weeks in advance.

The signature drink is the Stack Overflow Latte: a double shot of espresso, oat milk, maple syrup, and a pinch of sea salt. It costs $6.50.

Our dog policy: dogs are welcome on the patio but not inside, except for service animals. Keep a bowl of water by the patio door at all times.

The closing shift must count the register, wipe down every table, empty the grinder, and lock the back door. The last person out sets the alarm with code 4417.
```

<div style="page-break-after: always;"></div>

In your `rag.py` file, add the following:
```python
chunks = []
for file in Path("docs").glob("*.md"):
    chunks += [p.strip() for p in file.read_text(encoding="utf-8").split("\n\n") if p.strip()]
'''
This code opens each Markdown file directly inside the docs folder, splits its text at blank lines, and adds the resulting text chunks to a list called chunks. A heading can become its own chunk because the split is based on newlines.

Path("docs").glob("*.md")	        Finds files matching *.md directly inside docs. It skips subfolders.
file.read_text(encoding="utf-8")	Reads the entire file as a string.
.split()	                        Splits the string wherever it finds two consecutive 
                                        newline characters.
if p.strip()	                    Keeps the piece only if it contains something besides whitespace.
p.strip()	                        Removes whitespace from the beginning and end of the 
                                        piece being kept.
chunks += [...]	                    Extends chunks with the new pieces from this file.
'''
```
## Embedding
Turn every chunk into a vector. Similar meaning makes vectors for each chunk close together.

In your `rag.py` file, add the following:
```python
chunk_vectors = embed(chunks)
print(f"Indexed {len(chunks)} chunks\n") # Gives a list of chunks.
```

<div style="page-break-after: always;"></div>

## Searching
This turns the question into a vector also, then scores it against every chunk with cosine similarity. 
> Cosine similarity measures how closely two vectors point in the same direction. It compares their direction regardless of their length.
A cosine similarity closer to 1 means it's closer in meaning.

In your `rag.py` file, add the following:
```python
def retrieve(question, k=3): # k = How many chunks we want to return with each question
    q = embed([question])[0]
    scores = chunk_vectors @ q / (np.linalg.norm(chunk_vectors, axis=1) * np.linalg.norm(q))
    return [chunks[i] for i in np.argsort(scores)[::-1][:k]]
```
## Calling the LLM
In your `rag.py` file, add the following:
```python
while True:
    question = input("Ask: ")
    context = "\n\n".join(retrieve(question))
    # print(context) - You can use this to see the context the LLM is using.
    prompt = f"""Answer the question using ONLY the context below.
If the answer isn't in the context, say "I don't know".

Context:
{context}

Question: {question}"""
    print("\n" + ask_llm(prompt) + "\n")
```

Run `uv run .\rag.py` in your terminal to run program locally. You can now ask it questions, and it will reply.

![Ask](Ask.png)

<div style="page-break-after: always;"></div>

## Going further
What production RAG systems add:
- A vector database, such as Chroma or Pinecone once you have millions of chunks.
- Better chunking with overlap, headings, and keeping tables and code together.
- Reranking with a second model that re-sorts the top results for accuracy.
- Evals - A set of test questions to measure if changes make the answer worse or better.

## The full code for rag.py
> After attemoting to run the code, I ran into a problem. It turned out that chunk_vectors had an empty dimension. The most likely cause is that the script found zero Markdown chunks. After consulting with ChatGPT, the code below is a complete code block that will work. Set up ollama and qwen as described above, then create rag.py from the code below.  Run it using `uv run .\rag.py` in your terminal.

```python
import requests
import numpy as np
from pathlib import Path

OLLAMA = "http://localhost:11434"
EMBED_MODEL = "nomic-embed-text"
CHAT_MODEL = "qwen3:4b-instruct"

def embed(texts):
    r = requests.post(f"{OLLAMA}/api/embed", json={"model": EMBED_MODEL, "input": texts})
    return np.array(r.json()["embeddings"])


def ask_llm(prompt):
    r = requests.post(f"{OLLAMA}/api/chat", json={
        "model": CHAT_MODEL, "stream": False,
        "messages": [{"role": "user", "content": prompt}],
    })
    return r.json()["message"]["content"]

# Find docs/handbook.md relative to rag.py.
handbook_path = Path(__file__).resolve().parent / "handbook.md"

if not handbook_path.is_file():
    raise SystemExit(f"Handbook not found: {handbook_path}")

text = handbook_path.read_text(encoding="utf-8")

# Treat each blank-line-separated paragraph as a chunk.
chunks = [
    paragraph.strip()
    for paragraph in text.split("\n\n")
    if paragraph.strip()
]

if not chunks:
    raise SystemExit(f"The handbook is empty: {handbook_path}")

chunk_vectors = embed(chunks)
print(f"Indexed {len(chunks)} chunks from {handbook_path.name}\n")

def retrieve(question, k=3):
    q = embed([question])[0]
    scores = chunk_vectors @ q / (np.linalg.norm(chunk_vectors, axis=1) * np.linalg.norm(q))
    return [chunks[i] for i in np.argsort(scores)[::-1][:k]]


while True:
    question = input("Ask: ")
    context = "\n\n".join(retrieve(question))
    prompt = f"""Answer the question using ONLY the context below.
If the answer isn't in the context, say "I don't know".

Context:
{context}

Question: {question}"""
    print("\n" + ask_llm(prompt) + "\n")
```