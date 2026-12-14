# Hackathon 2 notes

Developers Institute — Week 9 Hackathon | 13–14 December 2026

## Project: Week-9-Hackathon
- Building a Retrieval-Augmented Generation (RAG) system that can ingest documents, extract their content, divide the text into chunks, generate embeddings, search for relevant passages and summarize the results.
- Working with Yehoudit. For the first version, the integrated application accepts plain text (.txt) files only. Word and PDF support are possible future improvements; experimenting with a parser does not mean that the format is supported by the finished application.
Work carried out so far:
1. Selected the Hackathon project.
2. Divided responsibilities.
3. Obtained a sample employee handbook (sample_handbook.txt).
4. Set up a dedicated GitHub repository.
5. Implemented initial file upload functionality.
6. Worked on extracting text from text and Word documents.
7. Developed file extension detection.
8. Added the requirements.txt file.
9. Worked on dividing document text into chunks.
10. Loaded a pretrained Sentence Transformer and generated document embeddings.
11. Converted user questions into embeddings.
12. Investigated Pinecone and chose FAISS for a simpler local, CPU-friendly vector store.
13. Built and populated the FAISS index and implemented similarity search.
14. Tested the command-line search and added support for multiple questions, blank input and an exit command.
15. Refined retrieval to distinguish overview questions from specific questions.
16. Experimented with Chainlit and resolved dependency conflicts sufficiently to launch it.
17. Merged development branches into main and began integration testing in Streamlit.
18. Identified that Streamlit still used mock search, and started replacing it with real FAISS search in cleanup.
19. Started improving file validation and handling questions for which information is not available.
20. Remaining: verify integrated retrieval and summarization, run regression tests and complete README.md.
    
## Original instructions
Create an AI-Powered Document Search and Summarization System
### Objective
Build an AI-driven tool to ingest documents, perform semantic search, and generate concise summaries of relevant sections.
Step-by-Step Instructions
1. Define Scope & Document Types
   - First, decide which document formats to support (PDF, Word, plain text).
   - Then, outline a high-level ingestion workflow: Upload → Text Extraction → Embedding → Vector Store → Query Interface → Summarization → Output.
2. Implement Document Ingestion & Text Extraction
   - First, set up file upload endpoints (e.g., in a simple Flask or Streamlit app).
   - Then, use a library like PyPDF2 or python-docx to extract raw text from each document.
3. Split & Preprocess Text
   - First, segment the extracted text into manageable chunks (e.g., 200–500 tokens per chunk).
   - Then, clean and normalize each chunk (remove headers, footers, whitespace).
4. Generate Embeddings
   - First, load a sentence-transformer model (e.g., all-MiniLM-L6-v2).
   - Then, compute embeddings for each text chunk.
5. Build & Populate the Vector Database
   - First, initialize FAISS or Pinecone index with CPU-friendly settings.
   - Then, insert your chunk embeddings and keep metadata (document ID, chunk index).
6. Create the Search Interface
   - First, build a query input form in your app.
   - Then, on query submission: embed the query, search the vector store for top-k chunks, and return the most relevant ones.
7. Summarize Retrieved Content
   - First, load a summarization model (e.g., BART-base or t5-small).
   - Then, pass the concatenated top-k chunks into the summarizer to produce a concise summary.
8. Evaluate Search & Summarization
   - First, assemble a test set of queries with ground-truth relevant passages and summaries.
   - Then, compute:
     - Search: precision@k, recall@k.
     - Summarization: BLEU, ROUGE, perplexity.
9. Optimize for CPU & Scale
   - First, ensure batch embedding and summarization with small batch sizes (2–4).
   - Then, disable large FAISS features (e.g., IVF) and subsample documents if needed.
10. (Bonus) Automate New Document Processing
    - First, set up a file-watcher or message queue to detect new uploads.
    - Then, trigger your ingestion → embedding → indexing pipeline automatically.
11. Document & Reflect
    - First, write a summary of your system architecture and component choices.
    - Then, analyze search accuracy, summarization quality, and CPU performance trade-offs.
### Before you get started
- Create a separate GitHub repository for all your work if you are going to collaborate with anyone.
- Give your partner the access necessary to work on that repository only. On a personal repository, invite the collaborator through Settings → Collaborators. Administrator access is normally unnecessary.
- Agree on responsibilities, file names, function inputs and outputs, and the first version's scope.
- Work in separate branches so each person can develop and test independently.
- A deadline of three days makes it particularly important to complete a working pipeline before adding optional features.
- 
Modules / Concepts / Libraries / Models
Area	Tools or concepts
* **Ingestion & extraction**:	Flask or Streamlit; PyPDF2, python-docx
* **Text splitting & preprocessing**:	Tokenizers; text-cleaning functions
* **Embeddings**:	sentence-transformers/all-MiniLM-L6-v2
* **Vector database**:	FAISS (CPU mode) or Pinecone
* **Search interface**:	Query UI (Streamlit/Flask), vector similarity search
* **Summarization**:	BART-base, T5-small; Hugging Face transformers
* **Evaluation metrics**:	Precision@k, Recall@k, BLEU, ROUGE, perplexity
* **Automation (bonus)**:	Watchdog or message queue; cron or Celery
* **Optimization**:	Small batches; simple FAISS flat index for small documents; subsampling if needed

## Files
### Initial experiments
- main.py: Main entry point for the initial application.
- file_checker.py: Determines the type of document.
- text_parser.py: Extracts text from text files.
- word_parser.py: Extracts text from modern Word (.docx) documents (not legacy .doc).
- sentence_transformer.py: Initial experiment generating embeddings from text chunks.

Introduced a pretrained Sentence Transformer model:
from sentence_transformers import SentenceTransformer

model = SentenceTransformer("all-MiniLM-L6-v2")
embeddings = model.encode(
    chunks,  # A list of text strings
    batch_size=4,
    show_progress_bar=True
)

## Integrated project components
| File | Purpose |
| --- | --- |
| `app.py` | Streamlit application: uploads, questions, results and summaries |
| `src/upload.py` | Saves uploaded documents |
| `src/chunking.py` | Cleans text and creates chunks with source metadata |
| `src/embeddings.py` | Loads the embedding model, embeds chunks and questions |
| `src/vector_store.py` | Builds a FAISS index, searches it and contains CLI retrieval logic |
| `src/summarizer.py` | Loads the summarization model and summarizes selected passages |
| `src/mock_search.py` | Temporary fake search used while developing the interface; must not be used for real retrieval |
| `data/samples/sample_handbook.txt` | Sample employee handbook |
| `requirements.txt` | Lists required Python packages |
| `README.md` | Documents the project, setup, usage, architecture, tests and limitations |


Initial experimental filenames should not be confused with the integrated project structure.

## Python libraries
| Package / Module | What it does |
| --- | --- |
| `streamlit` | Turns Python scripts into interactive web applications and dashboards. |
| `python-docx` | Reads, creates and modifies Word (.docx) documents. |
| `sentence-transformers` | Converts sentences and passages into semantic embeddings for search and similarity comparison. |
| `torch` | Provides tensors, automatic differentiation and neural-network training and inference on CPU or GPU. Also known as PyTorch. |
| `transformers` | Hugging Face library for downloading, running and fine-tuning pretrained machine-learning models. |
| `numpy` | Provides numerical arrays and mathematical operations; ensures embeddings are in the format required by FAISS. |
| `faiss-cpu` | Provides local vector similarity search using the CPU. Imported in Python as `faiss`. |
| `chainlit` | Builds chat interfaces and conversational AI applications without writing a separate frontend. |
| `PyPDF2` / `pypdf` | Extracts text and other information from PDF documents. Scanned documents may require OCR. |
| `evaluate` | Provides evaluation metrics for machine-learning models and NLP tasks. |
| `sentencepiece` | Provides subword tokenization used by language models such as T5. |
| `rouge_score` | Calculates ROUGE scores to evaluate the quality of generated summaries against reference summaries. |
| `huggingface_hub` | Provides access to pretrained models, datasets and other resources hosted on Hugging Face. |
| `opentelemetry-api` | Provides interfaces for application monitoring, tracing and performance measurements. |
| `opentelemetry-sdk` | Implements OpenTelemetry functionality for collecting and processing telemetry data. Used by frameworks such as Chainlit. |
| `pathlib` | Provides an object-oriented way to work with file paths, directories and file extensions. |
| `re` | Provides regular expressions for searching, cleaning, validating and manipulating text. |
| `collections` | Provides specialized data structures, such as `Counter`, used to identify repeated lines and count occurrences. |
| `functools` | Provides function utilities, including `lru_cache`, used to prevent the embedding model from being repeatedly loaded. |
| `time` | Provides time-related functions, including `perf_counter()`, used to measure application performance. |

Built-in modules do not require separate pip installations: pathlib (paths and extensions), re (regular expressions), functools (caching), time (timing), collections (counters and other containers).

## Git and GitHub
Git is a version-control system on my computer; GitHub hosts Git repositories and provides collaboration tools such as pull requests, reviews and branch management.
### Useful terminology
- Repository (repo): project's files and version history.
- Branch: an independent line of development. Changes in cleanup are not automatically changes in main.
- main: primary shared branch.
- Working tree: the local files, including uncommitted edits. Python runs these files, not the files on GitHub.
- Staging area: changes selected for the next commit.
- Commit: saved snapshot in local Git history.
- Remote / origin: reference to the hosted repository.
- Push: uploads local commits to a remote branch.
- Fetch: retrieves remote updates without integrating them into the current branch.
- Pull: retrieves and integrates remote changes.
- Pull request (PR): proposes merging one branch into another and enables review.
- Merge conflict: Git cannot automatically reconcile overlapping changes; a person must select or combine the correct code.
- .gitignore: excludes unnecessary or sensitive files from being newly tracked (does not untrack existing files).
  
### Git commands - Repository setup and configuration
| Command | What it does |
| --- | --- |
| `git --version` | Displays the installed version of Git. |
| `git init` | Initializes a new local Git repository. |
| `git clone <repository-url>` | Downloads a repository to a new local folder. |
| `git config --global user.name "Your Name"` | Configures the name associated with your Git commits. |
| `git config --global user.email "your@email.com"` | Configures the email address associated with your Git commits. |
| `git config --list` | Displays Git configuration settings. |
| `git remote -v` | Displays the remote repositories and their URLs. |
| `git remote add origin <repository-url>` | Connects a local repository to a remote GitHub repository. |
| `git remote set-url origin <repository-url>` | Changes the URL of an existing remote repository. |

### Git commands - Checking repository status and history
| Command | What it does |
| --- | --- |
| `git status` | Shows the current branch, pending edits and tracking status. |
| `git status -s` | Displays a shorter version of the repository status. |
| `git branch --show-current` | Shows only the current branch name. |
| `git log` | Displays the repository's commit history. |
| `git log --oneline` | Displays an abbreviated version of the commit history. |
| `git log -1 --oneline` | Displays the most recent local commit. |
| `git log --oneline --graph --all` | Shows branch and commit history as a graphical representation. |
| `git show <commit-id>` | Displays the details and changes associated with a specific commit. |
| `git ls-files` | Lists files currently tracked by Git. |

### Git commands - Creating and managing branches
| Command | What it does |
| --- | --- |
| `git branch` | Lists local branches; the asterisk indicates the active branch. |
| `git branch -a` | Lists local and remote-tracking branches. |
| `git branch -r` | Lists remote-tracking branches. |
| `git branch -v` | Lists local branches with their latest commit information. |
| `git branch -vv` | Lists local branches and their upstream tracking information. |
| `git branch my-feature` | Creates a new branch without switching to it. |
| `git switch cleanup` | Switches to the cleanup branch. |
| `git switch main` | Switches to the main branch. |
| `git switch -c my-feature` | Creates and switches to a new branch. |
| `git switch -` | Switches back to the previously active branch. |
| `git switch --track origin/cleanup` | Creates a local tracking branch if cleanup exists remotely but not locally. |
| `git branch -m new-name` | Renames the current local branch. |
| `git branch -d my-feature` | Deletes a local branch if Git considers it safely merged. |
| `git push origin --delete my-feature` | Deletes a branch from the remote repository. |

### Git Commands - Staging and committing changes
| Command | What it does |
| --- | --- |
| `git diff` | Shows unstaged modifications to tracked files. |
| `git diff app.py` | Shows unstaged modifications to a specific file. |
| `git diff --staged` | Shows staged modifications awaiting a commit. |
| `git diff main..cleanup` | Compares the committed contents of the main and cleanup branches. |
| `git add app.py` | Stages a specific file. |
| `git add .` | Stages changes under the current directory; review carefully. |
| `git add -A` | Stages all additions, modifications and deletions throughout the repository. |
| `git add -p` | Allows you to selectively stage individual sections of modified files. |
| `git commit -m "Connect Streamlit to FAISS"` | Saves staged changes locally with a descriptive commit message. |
| `git commit -am "Update application"` | Stages and commits changes to previously tracked files; does not include new untracked files. |
| `git commit --amend` | Modifies the most recent commit. Avoid amending commits already shared with others. |
| `git mv old.py new.py` | Renames or moves a file and stages the change. |
| `git rm old.py` | Removes a tracked file and stages its deletion. |

### Git commands - Synchronizing with GitHub
| Command | What it does |
| --- | --- |
| `git fetch origin` | Retrieves remote updates without integrating them into the current branch. |
| `git fetch --all` | Retrieves updates from all configured remote repositories. |
| `git fetch --prune` | Updates remote-tracking information and removes references to deleted remote branches. |
| `git pull` | Retrieves and integrates changes from the configured upstream branch. |
| `git pull origin main` | Retrieves changes from remote main and integrates them into the currently active branch. |
| `git pull --ff-only origin cleanup` | Updates the current branch from remote cleanup only when a fast-forward is possible. |
| `git push -u origin cleanup` | Pushes cleanup to GitHub and sets upstream tracking. |
| `git push` | Pushes local commits to the configured remote branch in a typical tracking setup. |
| `git push origin cleanup` | Pushes the local cleanup branch to GitHub. |
| `git log HEAD..origin/main --oneline` | Shows commits on remote-tracking main that are not in the current local commit. |
| `git log origin/main..HEAD --oneline` | Shows commits in the current local history that are not in remote-tracking main. |

### Git commands - Merging branches and resolving conflicts
| Command | What it does |
| --- | --- |
| `git merge cleanup` | Merges cleanup into the currently active branch. |
| `git merge origin/main` | Merges the locally known remote main branch into the current branch. Run git fetch first to refresh it. |
| `git merge --no-ff cleanup` | Creates a merge commit when merging cleanup if it is not already fully merged. |
| `git merge --abort` | Attempts to cancel an unfinished merge and restore the pre-merge state. |
| `git branch --merged` | Lists branches already merged into the current branch. |
| `git branch --no-merged` | Lists branches not yet fully merged into the current branch. |
| `git diff --name-only --diff-filter=U` | Lists files containing unresolved merge conflicts. |
| `git mergetool` | Opens the configured merge-conflict resolution tool. |
| `git cherry-pick <commit-id>` | Applies the changes from a selected commit to the current branch. |
| `git rebase main` | Reapplies the current branch's commits on top of main, rewriting their history. |
| `git rebase --continue` | Continues an interrupted rebase after conflicts have been resolved and staged. |
| `git rebase --abort` | Cancels an unfinished rebase and returns to its original state. |

[!IMPORTANT] When you run `git merge cleanup`, cleanup is merged into whichever branch is currently active. Always confirm your current branch before performing a merge.

### Git commands - Undoing changes and temporarily saving work
| Command | What it does |
| --- | --- |
| `git restore --staged app.py` | Removes app.py from the staging area without deleting your working changes. |
| `git restore app.py` | Discards unstaged changes to app.py and restores it from the index. |
| `git revert <commit-id>` | Creates a new commit that reverses the changes introduced by an earlier commit. |
| `git stash` | Temporarily stores uncommitted changes to tracked files. |
| `git stash -u` | Temporarily stores changes to tracked files and includes untracked files. |
| `git stash push -m "Work in progress"` | Temporarily stores changes with a descriptive message. |
| `git stash list` | Displays temporarily stored changes. |
| `git stash show -p` | Displays the changes contained in the most recent stash. |
| `git stash apply` | Restores the most recent stash without removing it from the stash list. |
| `git stash pop` | Restores the most recent stash and removes it from the list if successfully applied. |
| `git stash drop` | Deletes the most recent stash without restoring its changes. |
| `git reflog` | Displays local reference history and can help locate previously accessible commits. |

### Git commands - Commands to use with caution
[!CAUTION] These commands are worth knowing, but you should be particularly careful when using them in a shared repository.

| Command | What it does |
| --- | --- |
| `git reset --soft HEAD~1` | Undoes the latest commit while keeping its changes staged. |
| `git reset --mixed HEAD~1` | Undoes the latest commit while keeping its changes unstaged. |
| `git reset --hard HEAD~1` | Removes the latest commit from the current branch and discards tracked local changes. |
| `git branch -D my-feature` | Forces deletion of a local branch, even if it has not been merged. |
| `git push --force` | Forces an update to a remote branch and can overwrite someone else's commits. |
| `git push --force-with-lease` | Forces a remote update with an additional check against unexpected remote changes. |
| `git clean -n` | Previews which untracked files would be deleted without deleting them. |
| `git clean -f` | Deletes eligible untracked files. |
| `git rm --cached <file>` | Removes a file from Git tracking while keeping the local copy. Also update .gitignore if necessary. |

For collaborative projects such as your hackathon, prefer `git revert` over rewriting shared commit history. Avoid force-pushing to `main`.

### Check which branch I am running
1. Stop Streamlit with Ctrl+C before switching branches.
2. In VS Code's terminal, run:
`git status`
`git branch --show-current`
1. If needed, switch to cleanup and update it (after safely saving or reviewing pending changes):
`git switch cleanup`
`git pull --ff-only origin cleanup`
`python -m streamlit run app.py`

If the pull cannot fast-forward, investigate the divergence instead of forcing it. VS Code also shows the branch name in the bottom-left status bar. An active virtual environment and an active Git branch are independent concepts.

### Recommended everyday Git workflow
This is the sequence I would recommend memorizing for your hackathon, capstone and future development projects.
1. Check your current branch
   `git status`
2. Update your local main branch
   `git switch main`
   `git pull --ff-only origin main`
3. Create a development branch
   `git switch -c my-feature`
4. Develop and test your code
   Make the necessary changes and run your tests.
5. Review your changes
   `git status`
   `git diff`
6. Stage and commit your changes
   `git add app.py`
   `git diff --staged`
   `git commit -m "Implement new functionality"`
7. Push your development branch to GitHub
   `git push -u origin my-feature`
8. Create a pull request on GitHub
   Review changes, resolve conflicts, verify tests and merge into main.
9. Update your local main branch
   `git switch main`
   `git pull --ff-only origin main`
10. Perform final regression testing
    Verify that the merged application works correctly.

## Recommended collaboration and merge workflow
1. Make sure the correct branch is active. Review existing edits with git status and git diff.
2. Develop and test the individual feature.
3. Stage only intended files, commit and push to the development branch.
4. On GitHub, open a pull request with base: main and compare: cleanup (or the relevant development branch).
5. Review Files changed, check that no partner functionality was accidentally removed, and ensure no secrets or generated files are included.
6. Resolve any conflicts before merging. "Can't automatically merge" means review and conflict resolution are required, not that the PR is impossible. A PR can still be created.
7. Test the integrated result, merge the PR, then update local main:
`git switch main`
`git pull --ff-only origin main`
`git status`
8. Run final regression tests against main.
If working locally to resolve conflicts, one possible workflow is to fetch origin, switch to cleanup, merge origin/main, inspect conflict markers, edit files, stage resolved files, commit if required and push cleanup. Do not blindly accept all incoming/current changes; preserve the working components from both team members. Avoid force pushes and destructive commands on shared branches.

### Useful .gitignore entries:
```
.venv*/
__pycache__/
*.pyc
.env
.streamlit/secrets.toml
```

Also exclude generated uploads, model caches or vector indexes if they should not be versioned. Keep sample data and requirements.txt. Never commit API keys or Hugging Face tokens.

## Python virtual environments and terminal commands
A virtual environment isolates installed Python libraries for a particular project. A virtual machine runs a separate operating system. They are not the same thing. A Git branch is independent of both.
### Setup on Windows / PowerShell

| Command | Purpose |
| --- | --- |
| `py -3.13 -m venv .venv313` | Creates a new virtual environment named `.venv313` using Python 3.13. |
| `.\.venv313\Scripts\Activate.ps1` | Activates the virtual environment in PowerShell. |
| `python -m pip install --upgrade pip setuptools wheel` | Upgrades the Python package installation and build tools. |
| `python -m pip install torch --index-url https://download.pytorch.org/whl/cpu` | Installs the CPU version of PyTorch. |
| `python -m pip install -r requirements.txt` | Installs all packages listed in requirements.txt. |
| `python -m pip check` | Checks installed packages for dependency conflicts. |

**Note:** Use the actual virtual environment folder name. If the environment was created as `.venv313_word` instead of `.venv313`, activate it using `.\.venv313_word\Scripts\Activate.ps1`. Do not mix up the two paths.

### Python Virtual Environment and Package Management Commands

| Command | Purpose |
| --- | --- |
| `py -0p` | Lists installed Python versions and their locations on Windows when using the Python launcher. |
| `python --version` | Displays the currently selected Python version. |
| `python -c "import sys; print(sys.executable)"` | Displays the full path of the currently active Python interpreter. |
| `python -m pip --version` | Displays the pip version, installation location and associated Python version. |
| `python -m pip list` | Lists installed Python packages and their versions. |
| `python -m pip show streamlit` | Checks whether Streamlit is installed and displays information about the package. |
| `python -m pip freeze` | Lists installed Python packages in requirements-file format, typically with pinned versions. |
| `python -m pip freeze > requirements.txt` | Creates or overwrites requirements.txt with a snapshot of installed packages. Review before sharing. |
| `python -m pip check` | Checks installed packages for declared dependency conflicts. |
| `deactivate` | Deactivates the current virtual environment. |
| `Ctrl+C` | Interrupts a running process, such as Streamlit or Chainlit. |

Prefer python -m pip to plain pip to ensure the installation uses the intended interpreter. In VS Code, use Python: Select Interpreter to select the same environment used by the terminal. Pylance helps with code analysis and import warnings; it is not a library to import in Python.
Troubleshooting learned during this project
- "streamlit is not recognized" can mean that the virtual environment is inactive, Streamlit is absent from that environment, or its executable is not on PATH. Activate the appropriate environment, verify it with python -m pip show streamlit, and run python -m streamlit run app.py.
- Installing python-docx, torch or other packages in Python 3.14 does not make them available in a separate Python 3.13 environment.
- Hugging Face warnings about unauthenticated requests do not necessarily mean that a public model cannot be downloaded. First downloads may take time; authenticate securely if required.
- Chainlit and OpenTelemetry dependency conflicts came up during setup. A downgrade command attempted during troubleshooting was:
python -m pip install "opentelemetry-sdk<1.46" "opentelemetry-api<1.46"
This is an example of a version constraint, not a universal fix. It can create conflicts with exporters requiring the newer SDK. Inspect all related package requirements, keep versions compatible and run pip check afterwards. Separate experimental environments can prevent Chainlit from interfering with Streamlit.

## How the RAG pipeline works
Document → Upload → Extract text → Clean and split → Embed document chunks → Build FAISS index

Question → Embed question → Search FAISS → Relevant passages → Summarize passages → Display result

RAG retrieves information from an external source before providing an answer. Our project uses document retrieval and a summarization model; it is simpler than a general-purpose question-answering chatbot.

## Document ingestion and chunking
- Use pathlib.Path to inspect file extensions: Path(file_path).suffix.lower().
- Check the supported file type before reading it; an extension check is not proof of valid file content.
- Clean whitespace, repeated headers, footers and page markers.
- Preserve paragraph or heading boundaries when useful. Flattening the text too early loses document structure.
- Our basic chunking uses 150 words and a 30-word overlap. Words and model tokens are not the same. Overlap prevents information near a chunk boundary from being lost.
- Keep metadata such as doc_id, chunk_id, source, text and optionally section to trace results to the original document.
- Empty documents must not be indexed.
  
## Embeddings
An embedding is a numerical vector representing the meaning of text. Semantically similar text often produces vectors that are close together. It is not a summary.
```
from sentence_transformers import SentenceTransformer

model = SentenceTransformer(
    "sentence-transformers/all-MiniLM-L6-v2",
    device="cpu"
)

document_vectors = model.encode(
    ["The standard working week is 37.5 hours."],
    batch_size=4,
    normalize_embeddings=True,
    convert_to_numpy=True
)
query_vector = model.encode(
    ["What are the working hours?"],
    normalize_embeddings=True,
    convert_to_numpy=True
)
```
- Use the same model and normalization settings for documents and questions.
- a`ll-MiniLM-L6-v2` produces 384-dimensional vectors; one question still needs a two-dimensional shape of (1, 384).
- Generate document vectors once per document, not for every question.
- Python's `lru_cache` can reuse the embedding model to avoid repeatedly loading it.
- Convert vectors to contiguous NumPy float32 arrays for FAISS.
  
## FAISS and Pinecone
Pinecone is a managed vector database service that can involve network access and setup. FAISS is a local similarity-search library and suited our small document and CPU-based project. FAISS primarily stores vectors; we keep matching text and metadata separately.
```
import faiss
import numpy as np

vectors = np.ascontiguousarray(document_vectors, dtype=np.float32)
query = np.ascontiguousarray(query_vector, dtype=np.float32)

index = faiss.IndexFlatIP(vectors.shape[1])
index.add(vectors)

scores, indices = index.search(query, k=1)
```

With normalized vectors, inner product corresponds to cosine similarity. Higher scores indicate greater similarity, not a percentage probability of correctness. IndexFlatIP performs exact search. IndexFlatL2 instead uses squared Euclidean distance, where smaller is closer.

## Search and relevance
- Top-k means take the k highest-ranked candidates, not necessarily k correct answers.
- A similarity threshold rejects results below a chosen score. Our CLI used 0.3 provisionally; 0.4 was proposed for Streamlit testing. Neither is a guarantee of relevance.
- Test both questions with known answers and questions with no answer before changing the threshold. Too low returns unrelated information; too high rejects legitimate queries.
- FAISS results must be mapped back to the corresponding chunks. Check index.ntotal against the number of chunks; skip invalid indices (-1).
- The CLI has paragraph and sentence indexes: overview questions can use paragraphs; specific questions can use sentences. Some known overview and working-hours questions also have section-heading rules that bypass semantic search. These are intentional heuristics, not general understanding.
- Debug output should show actual scores and accepted/rejected chunks during testing, but can be disabled for normal users.
- Return "Information not available" if there is no supported answer. A later improvement could validate names and other entities or use a question-aware answerability check.
Summarization
- `t5-small` is a pretrained text-to-text model that can summarize retrieved passages.
- The summarizer is distinct from the embedding model: embeddings help find text, while the summarizer produces shorter text.
- Select relevant passages within the tokenizer's input budget to avoid truncating important information. The main branch used a 500-token input budget as a practical setting.
- A summary of retrieved text is not necessarily a direct answer to the question. Do not summarize unrelated passages or generate a summary if no results pass the threshold.
- Keep original passages visible for verification. Avoid treating generated summaries as automatically factual.
  
## Streamlit integration
Run from the project root with the correct virtual environment and branch:
```
python -m streamlit run app.py
```
Streamlit reruns a script when widgets are interacted with. Use session state to retain the uploaded document, chunks and FAISS index for the current user session, and cache resource models when appropriate.

- Store chunks when processing the document.
`st.session_state["chunks"] = chunks`
- Retrieve chunks later when asking a question.
`chunks = st.session_state["chunks"]`

These lines are opposites. Both are necessary. When a different file is uploaded, clear the old chunks and index and then create new ones. Prefer a content hash if a filename and file size are not sufficient to identify changes.

### User-friendly file validation
Streamlit's built-in file-type error can be technical. To customize it, accept an upload and check the extension before saving or reading it:
```
from pathlib import Path

uploaded_file = st.file_uploader(
    "Upload your document",
    type=None,
    help="Only text (.txt) files are currently supported."
)

if uploaded_file is not None:
    if Path(uploaded_file.name).suffix.lower() != ".txt":
        st.error("The file type you used is not currently supported. "
                 "Please only upload text (.txt) files.")
        uploaded_file = None
```

Extension checks do not validate content, so also handle decoding errors, empty files and unexpected file contents.

### Replace mock search with real FAISS retrieval
The original mock_search.py ignored the question and returned the first three chunks with fake scores of 0.9. This explained why asking "Tell me about Barry" returned company information.

## Integration cleanup
The proposed integration in cleanup should:
1. Import generate_embeddings and embed_query from src.embeddings.
2. Import build_index and search_index from src.vector_store.
3. After uploading and chunking, generate document embeddings, build the index and store both chunks and index in session state.
4. Remove the mock_search import AND replace its call.
5. When a question is entered, embed the question and search the stored index.
6. If no results are returned, show an unavailable-information message and do not summarize.
7. Otherwise display the relevant passages and summarize them.

### During document upload:
```
embeddings = generate_embeddings(chunks)
index = build_index(embeddings, verbose=False)
st.session_state["chunks"] = chunks
st.session_state["index"] = index

# During question submission:
results = search_index(
    st.session_state["index"],
    embed_query(question),
    st.session_state["chunks"],
    k=3,
    threshold=0.4,
    debug=True
)

if not results:
    st.warning("Information not available in the uploaded document.")
    st.stop()
```

The snippets show the intended integration, not a complete `app.py`.` The CLI's `answer_question` function is a separate route and its special paragraph/sentence logic does not automatically run in Streamlit. The integration changes must be tested before merging cleanup into main.

## Testing the application
In VS Code, open another terminal with Terminal → New Terminal (or the + button). Streamlit can run in the first terminal while individual components are tested in the second. Activate the same virtual environment in each terminal.

### Terminal 1
`python -m streamlit run app.py`

### Terminal 2 (from project root)
```
python -m src.chunking
python -m src.embeddings
python -m src.vector_store
```

Use `python -m src.vector_store` rather than directly executing src/vector_store.py when the module imports other modules using the src package path. The CLI currently loads the sample handbook, allows repeated queries and exits with exit or Ctrl+C.

## Suggested regression tests
| ID | Test | Expected result |
| --- | --- | --- |
| UPL-01 | Upload `sample_handbook.txt` | Document accepted, chunks and FAISS index created. |
| UPL-02 | Upload a `.docx` file | User-friendly unsupported file message displayed. |
| UPL-03 | Upload a PDF file | User-friendly unsupported file message displayed. |
| UPL-04 | Upload an empty text file | Empty document warning displayed; no index created. |
| UPL-05 | Replace the uploaded document | Previous FAISS index is not used. |
| UPL-06 | Upload a modified file with the same filename | New document content is indexed. |
| QRY-01 | Tell me about the company | Relevant introductory company information. |
| QRY-02 | What are the working hours? | 37.5 hours per week. |
| QRY-03 | How do I request annual leave? | Relevant annual leave policy, if documented. |
| QRY-04 | Tell me about Barry | Information not available. |
| QRY-05 | Ask about the New York Jets | Information not available. |
| QRY-06 | Submit a blank question | User-friendly validation message displayed. |
| QRY-07 | Submit multiple different questions | No unnecessary model reload or index rebuild. |
| INT-01 | Inspect debug output | Actual FAISS similarity scores and matching source chunks displayed. |
| INT-02 | No accepted search results | Summarization model is not called. |
| SUM-01 | Summarize relevant passages | Summary is concise, relevant and faithful to the source document. |
| CLI-01 | Type `exit` | Command-line application terminates cleanly. |

## Known issues
**Known observations before the integration fix**: unsupported file messages were technical and a question about Barry returned company information. Earlier CLI tests returned the working-hours answer correctly but broad questions were sometimes unhelpful. These are observations, not proof that the final application has passed. Record actual result, pass/fail, branch/commit and environment for each test when executed.

## Evaluation metrics
| Metric | Meaning |
| --- | --- |
| Precision@k | Number of relevant passages among the top k retrieved results divided by k. |
| Recall@k | Number of relevant passages retrieved among the top k results divided by the total number of known relevant passages. |
| BLEU | Measures n-gram precision-based overlap between generated and reference text, including a brevity penalty for excessively short generated text. |
| ROUGE | Measures overlap between generated and reference summaries. ROUGE-1 uses unigrams, ROUGE-2 uses bigrams, and ROUGE-L uses the longest common subsequence. |
| Perplexity | The exponential of the average negative log-likelihood. Measures how well a language model predicts text, rather than the factual accuracy of an answer. |

**Example**: if 2 of the top 3 passages are relevant and there are 4 relevant passages in total, precision@3 = 2/3 and recall@3 = 2/4.

Evaluation requires reference passages and summaries. BLEU and ROUGE can miss correct paraphrases, and none of these scores alone guarantees a factually correct answer. Manual assessment of relevance and source faithfulness is valuable for small projects.

## CPU performance and lessons learned
- Use the small `all-MiniLM-L6-v2` embedding model and `t5-small` summarizer on CPU.
- Load models only once, embed documents in small batches (e.g., 4) and build indexes once per document.
- Use a simple flat FAISS index for our small document instead of complex indexing methods.
- Limit `top-k` and summarizer token input; time operations with time.perf_counter().
- Separate debugging from normal output.
- Test individual functions before integration, then test the entire user workflow.
- A successful Git merge is not proof that the application works. Imports, missing processing steps, temporary mock code and mismatched assumptions can still break the integrated system.
- Keep `requirements.txt` synchronized and record how to reproduce the environment.
- For this class project, prioritize a functioning, documented TXT-only application rather than adding PDF/DOCX support or new infrastructure before the deadline.

## README.md notes
A useful final README should include:
1. Project objective and contributors.
2. Supported input formats and current limitations.
3. Architecture and component descriptions.
4. Python version, setup instructions and requirements.
5. How to run Streamlit and the CLI tests.
6. Sample questions and actual expected/observed results.
7. Evaluation methodology and measured results, if available.
8. Known issues, CPU performance and possible future improvements.

Markdown supports headings, lists, tables and fenced code blocks. Use checkboxes for progress (e.g., - [x] Completed, - [ ] Pending). GitHub Markdown does not reliably support arbitrary red/green text styling; checkboxes or status badges are clearer.

## References for later review
- Git documentation: https://git-scm.com/docs
- Python virtual environments: https://docs.python.org/3/library/venv.html
- Streamlit documentation: https://docs.streamlit.io/
- Sentence Transformers: https://www.sbert.net/
- FAISS: https://github.com/facebookresearch/faiss
- Hugging Face Transformers: https://huggingface.co/docs/transformers/
- Project repository: https://github.com/barryhammer/Week-9-Hackathon/