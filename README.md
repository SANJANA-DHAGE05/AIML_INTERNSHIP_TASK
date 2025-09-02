# Freshservice API Assistant

## Project Overview

This project implements a Retrieval-Augmented Generation (RAG) system to answer user questions about the Freshservice API. It scrapes or curates the API documentation, processes it into searchable chunks, and integrates a Large Language Model (LLM) to generate detailed, context-aware answers using retrieved documentation.

## Features

- Scrapes or curates Freshservice API docs focusing on ticket attributes and operations.
- Splits documentation into semantic chunks with SentenceTransformers.
- Uses GPT-2 based LLM for answer generation conditioned on relevant docs.
- Interactive Streamlit UI to input API queries and see answers.
- Supports common API operations such as creating, updating, listing, annotating, and deleting tickets.

## Project Structure

├── app.py # Streamlit UI for querying the assistant
├── rag.py # RAG pipeline combining retrieval and generation
├── api_ticket_attributes.txt # Scraped or curated Freshservice API documentation
├── scraper.py # (Optional) scraper script if implemented
├── README.md # Project documentation (this file)
├── requirements.txt # Python dependencies list
└── demo_video.mp4 # Optional demo video of project usage



## Installation

1. Clone the repository.

2. Create and activate a Python virtual environment:

python -m venv venv
source venv/bin/activate # Windows: venv\Scripts\activate


3. Install dependencies:

pip install -r requirements.txt



## Usage

1. Ensure `api_ticket_attributes.txt` contains your scraped or curated documentation.

2. Run the user interface with Streamlit:

streamlit run app.py

3. Enter your API questions in the input box, for example:

- "Give me the curl command to create a ticket."
- "How to update ticket status?"
- "Show me how to add a note to a ticket."

## How It Works

- Documents are chunked and embedded into vector space for retrieval.
- User queries are encoded and matched to relevant chunks.
- The LLM generates answers conditioned on retrieved documentation to ensure factual results.
- The Streamlit UI displays answers interactively.

## Example Query & Expected Output

- Input: "Give me the curl command to create a ticket."
- Output: A detailed curl command with descriptions and parameters from the API docs.

## Future Improvements

- Automate scraping to dynamically keep documentation updated.
- Show citations and confidence scores alongside answers.
- Integrate larger or fine-tuned LLMs like GPT-3.5 for better accuracy.
- Enhance UI with query history, multi-language support, and file uploads.

## References

- Freshservice API Documentation: https://api.freshservice.com/#ticket_attributes  
- HuggingFace Transformers: https://huggingface.co/transformers/  
- SentenceTransformers: https://www.sbert.net/

