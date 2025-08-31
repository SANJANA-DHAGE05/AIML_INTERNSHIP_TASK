from sentence_transformers import SentenceTransformer, util
from transformers import pipeline
import torch

def load_documentation(file_path="api_ticket_attributes.txt"):
    """Load scraped API documentation text from file, with error handling."""
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            content = f.read()
            if not content.strip():
                return "No documentation content found in file."
            return content
    except FileNotFoundError:
        return "Documentation file not found. Please ensure 'api_ticket_attributes.txt' exists."

# Load embedding model for retrieval
embedding_model = SentenceTransformer('all-MiniLM-L6-v2')

# Load GPT-2 generator model
generator = pipeline("text-generation", model="gpt2")

def chunk_documentation(text, chunk_size=500):
    """Split text into chunks for retrieval."""
    words = text.split()
    return [" ".join(words[i:i+chunk_size]) for i in range(0, len(words), chunk_size)]

def build_embeddings(chunks):
    """Encode document chunks to tensor embeddings."""
    return embedding_model.encode(chunks, convert_to_tensor=True)

def retrieve_relevant_chunk(query, chunks, chunk_embeddings):
    """Retrieve the most relevant chunk for the query."""
    query_embedding = embedding_model.encode(query, convert_to_tensor=True)
    hits = util.semantic_search(query_embedding, chunk_embeddings, top_k=1)
    return chunks[hits[0][0]['corpus_id']]

def generate_answer(prompt):
    results = generator(
        prompt,
        max_new_tokens=100,
        truncation=True,
        pad_token_id=generator.tokenizer.eos_token_id,
        do_sample=False  # deterministic output
    )
    return results[0]['generated_text'].strip()


def run_cli():
    print("Welcome to the Freshservice API Assistant CLI!")
    print("Type your API question and press Enter. Type 'exit' to quit.")

    while True:
        user_query = input("\nEnter your API question (or type 'exit' to quit): ")
        if user_query.strip().lower() == "exit":
            print("Goodbye!")
            break

        relevant_chunk = retrieve_relevant_chunk(user_query, docs_chunks, embeddings)
        prompt = f"API documentation:\n{relevant_chunk}\n\nQuestion: {user_query}\nAnswer:"
        answer = generate_answer(prompt)

        print("\nAnswer:\n" + "-" * 40)
        print(answer)
        print("-" * 40)


if __name__ == "__main__":
    # Load docs and embeddings as before
    docs_text = load_documentation()
    docs_chunks = chunk_documentation(docs_text)
    embeddings = build_embeddings(docs_chunks)

    run_cli()

if __name__ == "__main__":
    print("Loading and processing documentation...")
    docs_text = load_documentation()
    print("Documentation loaded (first 500 chars):")
    print(docs_text[:500])
    docs_chunks = chunk_documentation(docs_text)
    embeddings = build_embeddings(docs_chunks)
    print(f"Loaded {len(docs_chunks)} chunks.")

    while True:
        user_query = input("\nEnter your API question (or type 'exit' to quit): ")
        if user_query.strip().lower() == "exit":
            break

        relevant_chunk = retrieve_relevant_chunk(user_query, docs_chunks, embeddings)
        prompt = f"API documentation:\n{relevant_chunk}\n\nQuestion: {user_query}\nAnswer:"
        answer = generate_answer(prompt)
        print("\nAnswer:", answer)

