import streamlit as st
from sentence_transformers import SentenceTransformer, util
from transformers import pipeline
from sentence_transformers import SentenceTransformer

embedding_model = SentenceTransformer('all-MiniLM-L6-v2', device='cpu')


# Load models explicitly on CPU to avoid meta tensor error
embedding_model = SentenceTransformer('all-MiniLM-L6-v2', device='cpu')
generator = pipeline("text-generation", model="gpt2")

def load_documentation(file_path="api_ticket_attributes.txt"):
    try:
        with open(file_path, "r", encoding="utf-8") as f:
            content = f.read()
            if not content.strip():
                return "No documentation content found in file."
            return content
    except FileNotFoundError:
        return "Documentation file not found. Please ensure 'api_ticket_attributes.txt' exists."

def chunk_documentation(text, chunk_size=500):
    words = text.split()
    return [" ".join(words[i:i+chunk_size]) for i in range(0, len(words), chunk_size)]

def build_embeddings(chunks):
    return embedding_model.encode(chunks, convert_to_tensor=True)

def retrieve_relevant_chunk(query, chunks, chunk_embeddings):
    query_embedding = embedding_model.encode(query, convert_to_tensor=True)
    hits = util.semantic_search(query_embedding, chunk_embeddings, top_k=1)
    return chunks[hits[0][0]['corpus_id']]

def generate_answer(prompt):
    results = generator(
        prompt,
        max_new_tokens=100,
        truncation=True,
        pad_token_id=generator.tokenizer.eos_token_id,
        do_sample=False
    )
    return results[0]['generated_text'].strip()

# Load documentation and build embeddings once on app start
docs_text = load_documentation()
docs_chunks = chunk_documentation(docs_text)
embeddings = build_embeddings(docs_chunks)

st.title("Freshservice API Assistant")

user_query = st.text_input("Enter your API question:")

if st.button("Ask") and user_query.strip():
    relevant_chunk = retrieve_relevant_chunk(user_query, docs_chunks, embeddings)
    prompt = f"API documentation:\n{relevant_chunk}\n\nQuestion: {user_query}\nAnswer:"
    answer = generate_answer(prompt)

    st.subheader("Answer")
    st.write(answer)
