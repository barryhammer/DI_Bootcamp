"""Desktop chat for the Byte Bistro handbook. Requires Python with Tk and Ollama."""

import json
import math
from pathlib import Path
from queue import Empty, Queue
from threading import Thread
import tkinter as tk
from tkinter import ttk
from tkinter.scrolledtext import ScrolledText
from urllib.error import HTTPError, URLError
from urllib.request import Request, urlopen


OLLAMA = "http://localhost:11434"
EMBED_MODEL = "nomic-embed-text"
CHAT_MODEL = "qwen3:4b-instruct"
HANDBOOK = Path(__file__).resolve().with_name("handbook.md")


def ollama_post(endpoint, model, **payload):
    """Send JSON to the local Ollama server and give actionable errors."""
    request = Request(
        f"{OLLAMA}{endpoint}",
        data=json.dumps({"model": model, **payload}).encode("utf-8"),
        headers={"Content-Type": "application/json"},
    )
    try:
        with urlopen(request, timeout=180) as response:
            return json.load(response)
    except HTTPError as error:
        detail = error.read().decode("utf-8", errors="replace")
        if error.code == 404 and "model" in detail.lower():
            raise RuntimeError(f"Download the missing model with ollama pull {model}.") from error
        raise RuntimeError(f"Ollama returned HTTP {error.code} for {model}. {detail}") from error
    except (TimeoutError, URLError) as error:
        if isinstance(error, TimeoutError) or isinstance(error.reason, TimeoutError):
            raise RuntimeError("Ollama took too long to respond. Try sending the question again.") from error
        raise RuntimeError("Open Ollama and try again. The app could not reach localhost:11434.") from error


def embed(texts):
    # Unit vectors let us calculate cosine similarity with a dot product.
    vectors = ollama_post("/api/embed", EMBED_MODEL, input=texts)["embeddings"]
    normalized = []
    for vector in vectors:
        norm = math.hypot(*vector)
        if not norm:
            raise RuntimeError("Ollama returned an empty or zero embedding.")
        normalized.append([value / norm for value in vector])
    if len(normalized) != len(texts):
        raise RuntimeError("Ollama returned an unexpected number of embeddings.")
    return normalized


class HandbookRag:
    def __init__(self):
        self.chunks = []
        self.vectors = []

    def build_index(self):
        """Load the handbook and embed each paragraph once per session."""
        if not HANDBOOK.is_file():
            raise RuntimeError(f"Put handbook.md next to this app and try again.\nExpected location: {HANDBOOK}")
        text = HANDBOOK.read_text(encoding="utf-8-sig")
        chunks = [paragraph.strip() for paragraph in text.split("\n\n") if paragraph.strip()]
        if not chunks:
            raise RuntimeError("The handbook is empty. Add the handbook text and try again.")
        self.vectors = embed(chunks)
        self.chunks = chunks

    def answer(self, question):
        """Find the three closest paragraphs and send them with the question."""
        if not self.chunks:
            self.build_index()
        query = embed([question])[0]
        scores = [math.sumprod(vector, query) for vector in self.vectors]
        best = sorted(range(len(scores)), key=scores.__getitem__, reverse=True)[:3]
        context = "\n\n".join(self.chunks[index] for index in best)
        prompt = f"""Answer the question using only the handbook context below.
If the answer isn't in the context, say "I don't know."

Context:
{context}

Question: {question}"""
        reply = ollama_post(
            "/api/chat", CHAT_MODEL, stream=False,
            messages=[{"role": "user", "content": prompt}],
        )["message"]["content"].strip()
        return reply or "Ollama returned an empty answer. Try asking again."


class ChatWindow:
    def __init__(self, root):
        self.root = root
        self.rag = HandbookRag()
        self.results = Queue()
        root.title("Byte Bistro Handbook Chat")
        root.geometry("740x540")
        root.minsize(480, 360)

        panel = ttk.Frame(root, padding=18)
        panel.pack(fill="both", expand=True)
        # Give the transcript the flexible row so it cannot crowd out the prompt.
        panel.columnconfigure(0, weight=1)
        panel.rowconfigure(1, weight=1)

        header = ttk.Frame(panel)
        header.grid(row=0, column=0, sticky="ew", pady=(0, 12))
        ttk.Label(header, text="Byte Bistro Handbook Chat", font=("Segoe UI", 17, "bold")).pack(side="left")
        ttk.Button(header, text="Close", command=root.destroy).pack(side="right")

        composer = ttk.Frame(panel)
        composer.grid(row=2, column=0, sticky="ew", pady=(12, 4))
        composer.columnconfigure(0, weight=1)
        ttk.Label(composer, text="Type your question").grid(
            row=0, column=0, columnspan=2, sticky="w", pady=(0, 4)
        )
        self.entry = ttk.Entry(composer, font=("Segoe UI", 11))
        self.entry.grid(row=1, column=0, sticky="ew", ipady=5)
        self.entry.bind("<Return>", self.ask)
        self.ask_button = ttk.Button(composer, text="Ask", command=self.ask)
        self.ask_button.grid(row=1, column=1, sticky="ns", padx=(8, 0))

        self.status = tk.StringVar(value="Ready · Press Enter to send")
        ttk.Label(panel, textvariable=self.status).grid(row=3, column=0, sticky="w")

        self.transcript = ScrolledText(
            panel, width=1, height=1, wrap="word", state="disabled",
            font=("Segoe UI", 11), padx=14, pady=12,
            background="#f4f7fb", foreground="#17243a",
        )
        self.transcript.grid(row=1, column=0, sticky="nsew")
        self.transcript.tag_configure("You", foreground="#184c87", font=("Segoe UI", 11, "bold"))
        self.transcript.tag_configure("Handbook assistant", foreground="#176254", font=("Segoe UI", 11, "bold"))
        self.transcript.tag_configure("App", foreground="#773a20", font=("Segoe UI", 11, "bold"))
        self.add_message("Handbook assistant", "Ask me about opening hours, staff benefits, or another topic in the handbook.")
        self.entry.focus_set()

    def add_message(self, speaker, message):
        self.transcript.configure(state="normal")
        self.transcript.insert("end", f"{speaker}\n", speaker)
        self.transcript.insert("end", f"{message}\n\n")
        self.transcript.configure(state="disabled")
        self.transcript.see("end")

    def ask(self, event=None):
        if self.ask_button.instate(["disabled"]):
            return
        question = self.entry.get().strip()
        if not question:
            self.status.set("Type a question first.")
            return

        self.add_message("You", question)
        self.entry.delete(0, "end")
        self.entry.state(["disabled"])
        self.ask_button.state(["disabled"])
        message = "Searching the handbook…" if self.rag.chunks else "Indexing the handbook and finding an answer…"
        self.status.set(message)

        # Ollama runs in a background thread. Only Tk's main thread updates widgets.
        Thread(target=self.fetch_answer, args=(question,), daemon=True).start()
        self.root.after(100, self.receive_answer)

    def fetch_answer(self, question):
        try:
            self.results.put(("Handbook assistant", self.rag.answer(question)))
        except Exception as error:
            self.results.put(("App", f"Could not answer. {error}"))

    def receive_answer(self):
        try:
            speaker, message = self.results.get_nowait()
        except Empty:
            self.root.after(100, self.receive_answer)
            return

        self.add_message(speaker, message)
        self.ask_button.state(["!disabled"])
        self.entry.state(["!disabled"])
        self.entry.focus_set()
        self.status.set("Ready · Press Enter to send")


if __name__ == "__main__":
    window = tk.Tk()
    ChatWindow(window)
    window.mainloop()
