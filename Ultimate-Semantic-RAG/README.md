# Ultimate-Semantic-RAG
A complete Retrieval Augmented Generation (RAG) pipeline demo using embeddings, vector search, and LLMs. Includes semantic search, context retrieval, and generative AI integration with Docker + Weaviate.

## 📖 Overview
This project demonstrates a **Retrieval Augmented Generation (RAG)** pipeline using embeddings, vector search, and large language models (LLMs). It integrates **Weaviate** as the vector database, **OpenAI embeddings** (or open-source alternatives like BGE-M3/Qwen3), and **GPT-4/Claude** for generation.

## 🚀 Features
- Semantic search with embeddings
- Context retrieval from vector database
- Integration with LLMs for answer generation
- Dockerized setup for easy deployment
- Extensible design for experimentation

## 🛠 Tech Stack
- **Python** for orchestration
- **Weaviate** (vector database)
- **OpenAI / Hugging Face embeddings**
- **Docker & Docker Compose**
- **LLMs (GPT-4, Claude, Gemini, LLaMA)**

## 📂 Project Structure
├── data/              # Sample documents
├── src/               # Python scripts
├── docker-compose.yml # Container setup
├── requirements.txt   # Dependencies
└── README.md          # Project documentation


## ⚡ Quick Start
1. Clone the repo:
   ```bash
   git clone https://github.com/<your-username>/Ultimate-Semantic-RAG.git
   cd Ultimate-Semantic-RAG

## Start services with Docker:
cmd:
docker-compose up -d
Insert sample data and run queries.

