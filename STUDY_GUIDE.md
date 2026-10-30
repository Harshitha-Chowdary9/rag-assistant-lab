# Study guide - fill this in as you build

This file is YOURS. After each milestone, answer the questions in your own
words before moving on. These are exactly the things interviewers ask about a
RAG project, and answers you wrote yourself are the ones you remember under
pressure. (The skeletons have hints; this file has no answers on purpose.)

## Milestone 1 - setup and configuration
- Why does the API key live in .env and not in the code? What would happen if you committed it?
- What does load_dotenv() do?
- In one sentence: what did the doctor script check, and why is a script better than checking by hand?

## Milestone 2 - first LLM call
- What is a "chat model wrapper"? What does LangChain give you over calling the Gemini API directly?
- What does temperature=0 do? When would you NOT want it?
- How much does a Gemini call on the free tier cost? Where would you check your quota?

## Milestone 3 - loading and chunking
- Why do we split documents instead of embedding the whole file at once?
- What is chunk overlap for?
- What happens to retrieval quality if chunks are too big? Too small?

## Milestone 4 - embeddings and vector store
- You already used all-MiniLM-L6-v2 in message-risk-lab. What does its output look like (shape, meaning)?
- What does similarity_search actually compute, roughly?
- Why use a local embedding model here instead of a paid embeddings API?

## Milestone 5 - the RAG chain
- Write out the prompt your chain sends for a real question. What are its three parts?
- Why does the prompt say "answer ONLY from the context"? What failure does that prevent?
- Ask a question the docs cannot answer. What does the model do - and what would it do without that rule?

## Milestone 6 - evaluation
- Why is "it answered my question" not enough to call the assistant working?
- Change chunk_size from 500 to 2000 and re-run your eval. What changed?
- What would you add to the eval if this were a production system?

## Final stretch - talking about this project
- Describe the whole pipeline in 60 seconds out loud: document -> answer. Do it until it is smooth.
- What would you build next (chat history? a FastAPI endpoint? better retrieval?) and why?
