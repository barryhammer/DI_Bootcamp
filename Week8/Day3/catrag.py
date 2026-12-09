# sqrt calculates vector lengths. Path locates the data file.
from math import sqrt
from pathlib import Path

# Use the Ollama Python client to call the local models.
import ollama

# The embedding model turns text into vectors. The language model writes answers.
EMBEDDING_MODEL = "hf.co/CompendiumLabs/bge-base-en-v1.5-gguf"
LANGUAGE_MODEL = "hf.co/bartowski/Llama-3.2-1B-Instruct-GGUF"
# Look for the dataset next to this script, regardless of the terminal's folder.
DATA_FILE = Path(__file__).with_name("cat-facts.txt")


# Convert one piece of text to a vector (a list of numbers).
def embed(text):
    # Ollama returns a list of vectors. Take the first because we sent one input.
    return ollama.embed(model=EMBEDDING_MODEL, input=text)["embeddings"][0]


def cosine_similarity(a, b):
    # The vectors must have the same number of values for a valid comparison.
    if len(a) != len(b):
        raise ValueError(f"Embedding dimensions differ ({len(a)} and {len(b)}).")

    # Multiply matching values and add them up, then calculate each vector's length.
    dot_product = sum(x * y for x, y in zip(a, b))
    norm_a = sqrt(sum(x ** 2 for x in a))
    norm_b = sqrt(sum(y ** 2 for y in b))
    # A zero vector would cause division by zero.
    if norm_a == 0 or norm_b == 0:
        raise ValueError("Cannot compare a zero-length embedding vector.")

    # Dividing by both lengths compares the vectors' directions.
    return dot_product / (norm_a * norm_b)


def retrieve(query, vector_db, top_n=3):
    # Use the same model for questions and facts so their vectors are comparable.
    query_embedding = embed(query)
    similarities = []
    # Compare the question with every fact and keep each fact with its score.
    for chunk, embedding in vector_db:
        score = cosine_similarity(query_embedding, embedding)
        similarities.append((chunk, score))

    # Put the highest scores first and return up to the requested number of facts.
    similarities.sort(key=lambda item: item[1], reverse=True)
    return similarities[:top_n]


def main():
    # Treat each nonblank line as one chunk.
    try:
        # Read UTF-8 text, allowing an optional byte-order mark, and split it into lines.
        lines = DATA_FILE.read_text(encoding="utf-8-sig").splitlines()
    except OSError as error:
        raise SystemExit(f"Could not read {DATA_FILE}: {error}") from error
    except UnicodeError as error:
        raise SystemExit("Save cat-facts.txt as UTF-8 and try again.") from error

    # Trim whitespace from each line and skip blank lines.
    chunks = [line.strip() for line in lines if line.strip()]
    if not chunks:
        raise SystemExit("Add at least one fact to cat-facts.txt.")

    try:
        # Build the in-memory index once and reuse it for every question.
        print(f"Indexing {len(chunks)} facts...", flush=True)
        # Each entry pairs the original fact with its embedding.
        vector_db = [(chunk, embed(chunk)) for chunk in chunks]

        # Ask again after each answer. Exit commands are case-insensitive.
        while True:
            query = input("\nAsk me a question (or type bye or exit): ").strip()
            if query.casefold() in {"bye", "exit"}:
                break
            # Skip empty questions and show the prompt again.
            if not query:
                continue

            retrieved_knowledge = retrieve(query, vector_db)

            # Show only the facts. The underscore discards the score here.
            print("\nRetrieved knowledge:")
            for chunk, _ in retrieved_knowledge:
                print(f" - {chunk}")

            # Format the retrieved facts as bullets for the model's context.
            context = "\n".join(f"- {chunk}" for chunk, _ in retrieved_knowledge)
            instruction_prompt = (
                "Answer using only the facts in the context below. "
                "If the context does not contain the answer, say so.\n\n"
                f"Context:\n{context}"
            )

            # Send the instructions and the current question as separate messages.
            stream = ollama.chat(
                model=LANGUAGE_MODEL,
                messages=[
                    {"role": "system", "content": instruction_prompt},
                    {"role": "user", "content": query},
                ],
                stream=True,
            )

            print("\nChatbot response:")
            # Print each piece as it arrives. Flush makes it visible immediately.
            for part in stream:
                print(part["message"]["content"], end="", flush=True)
            print()
    # Let the user end the session with Ctrl+C or by closing the input stream.
    except (EOFError, KeyboardInterrupt):
        print()
    # Report connection, model, or embedding errors in the terminal.
    except ConnectionError as error:
        raise SystemExit("Could not connect to Ollama. Start Ollama and retry.") from error
    except ollama.ResponseError as error:
        raise SystemExit(f"Ollama error: {error}") from error
    except ValueError as error:
        raise SystemExit(str(error)) from error

    print("Goodbye!")


# Run the chat only when this file is executed directly.
if __name__ == "__main__":
    main()
