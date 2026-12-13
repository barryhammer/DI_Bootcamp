# Hackathon 2 notes
These are notes I'm taking for myself for future reference.

* Building a Retrieval-Augmented Generation (RAG) system that can ingest documents, extract their content, divide the text into chunks and generate embeddings.

1.	Selected the Hackathon project	
2.	Divided responsibilities 
3.	Obtained a sample employee handbook (sample_handbook.txt)	
4.	Set up a dedicated GitHub repository	
5.	Implemented initial file upload functionality	
6.	Worked on extracting text from text and Word documents	
7.	Developed file extension detection	
8.	Added the requirements.txt file	
9.	Worked on dividing document text into chunks	

## Original instructions
Create an AI-Powered Document Search and Summarization System

### Objective
Build an AI-driven tool to ingest documents, perform semantic search, and generate concise summaries of relevant sections.

### Step-by-Step Instructions
1. Define Scope & Document Types
    First, decide which document formats to support (PDF, Word, plain text).
    Then, outline a high-level ingestion workflow:
    Upload → Text Extraction → Embedding → Vector Store → Query Interface → Summarization → Output
2. Implement Document Ingestion & Text Extraction
    First, set up file upload endpoints (e.g., in a simple Flask or Streamlit app).
    Then, use a library like PyPDF2 or python-docx to extract raw text from each document.
3. Split & Preprocess Text
    First, segment the extracted text into manageable chunks (e.g., 200–500 tokens per chunk).
    Then, clean and normalize each chunk (remove headers, footers, whitespace).
4. Generate Embeddings
    First, load a sentence-transformer model (e.g., all-MiniLM-L6-v2).
    Then, compute embeddings for each text chunk.
5. Build & Populate the Vector Database
    First, initialize FAISS or Pinecone index with CPU-friendly settings.
    Then, insert your chunk embeddings and keep metadata (document ID, chunk index).
6. Create the Search Interface
    First, build a query input form in your app.
    Then, on query submission: embed the query, search the vector store for top‑k chunks, and return the most relevant ones.
7. Summarize Retrieved Content
    First, load a summarization model (e.g., BART-base or t5-small).
    Then, pass the concatenated top‑k chunks into the summarizer to produce a concise summary.
8. Evaluate Search & Summarization
    First, assemble a test set of queries with ground‑truth relevant passages and summaries.
    Then, compute:
        Search: precision@k, recall@k
        Summarization: BLEU, ROUGE, perplexity
9. Optimize for CPU & Scale
    First, ensure batch embedding and summarization with small batch sizes (2–4).
    Then, disable large FAISS features (e.g., IVF) and subsample documents if needed.
10. (Bonus) Automate New Document Processing
    First, set up a file-watcher or message queue to detect new uploads.
    Then, trigger your ingestion → embedding → indexing pipeline automatically.
11. Document & Reflect
    First, write a summary of your system architecture and component choices.
    Then, analyze search accuracy, summarization quality, and CPU performance trade‑offs.

## Before you get started
* Create a seperate GitHub repository for all your work if you are going to collaborate with anyone.
* Allow full access to your partner to that repository only.

## Modules/Concepts/Libraries/Models
* **Ingestion & Extraction**: 	Flask or Streamlit; PyPDF2, python-docx
* **Text Splitting & Preprocessing**:  	Tokenizers; text-cleaning functions
* **Embeddings**:  	sentence-transformers/all-MiniLM-L6-v2
* **Vector Database**:  	FAISS (CPU mode) or Pinecone
* **Search Interface**:  	Query UI (Streamlit/Flask), vector similarity search
* **Summarization**:  	BART-base, T5-small; Hugging Face transformers
* **Evaluation Metrics**:  	Precision@k, Recall@k, BLEU, ROUGE, perplexity
* **Automation (Bonus)**:  	Watchdog or message queue; cron or Celery
* **Optimization Tips**: 	small batch sizes; disable FAISS IVF; subsample documents

## Files
* `main.py`	Main entry point for the application
* `file_checker.py`	Determines the type of document
* `text_parser.py`	Extracts text from text files
* `word_parser.py`	Extracts text from Word documents
* `sentence_transformer.py`	Generates embeddings from text chunks  
  - Introduced a pretrained Sentence Transformer model. 
    ```python
    from sentence_transformers import SentenceTransformer
    model = SentenceTransformer("all-MiniLM-L6-v2")
    embeddings = model.encode(
        chunks,
        batch_size=4,
        show_progress_bar=True
    )
    ```
* `requirements.txt`	Lists required Python packages  
    `streamlit`: Lets you turn scripts into interactive web apps, dashboards, and AI tools using plain Python  
    `python-docx`: Lets you build interactive web apps that read uploaded Word documents or generate and download .docx files directly in memory  
    `sentence-transformers`: Lets you build interactive semantic search, document Q&A, or recommendation web apps entirely in Python without needing separate frontend or backend frameworks. Works in conjunction with `streamlit`
    `torch `: Sn open-source deep learning and scientific computing framework. It provides multi-dimensional arrays (tensors) with GPU acceleration and automatic differentiation for building and training neural networks.
    `transformers`: HuggingFace library for downloading, running, and fine-tuning pretrained machine learning models across text, vision, audio, and multimodal tasks.
    `chainlit`: Building chat interfaces and conversational AI applications without writing frontend code.
* `README.md`	Documents the project and its progress

## Git commands
* `py -3.13 -m venv .venv313`: Create a new virtual environment with the name venv13
* `.\.venv313_word\Scripts\Activate.ps1`: Activate venv13 virtual environment
* `python -m pip install --upgrade pip setuptools wheel`: Upgrade installation tools
* `python -m pip install torch --index-url https://download.pytorch.org/whl/cpu`: Install CPU version of PyTorch
* `python -m pip install -r requirements.txt`: Install packages listed in requirements.txt
* `python -m pip check`: Check for dependency conflicts
* `pip list`: List of Python packages
* `deactivate`: Deactivate virtual environment
* `Ctrl+C`: Hard stop running process

* `python -m pip install "opentelemetry-sdk<1.46" "opentelemetry-api<1.46"`: Downgrade installed library to different version.