import os
import asyncio
from dotenv import load_dotenv
from fastapi import APIRouter,Form,Request
from fastapi.responses import HTMLResponse
from langchain_huggingface import HuggingFaceEmbeddings
from langchain_pinecone import PineconeVectorStore
from langchain_cohere import ChatCohere
from langchain_core.prompts import ChatPromptTemplate
from langchain_core.output_parsers import StrOutputParser
from langchain_core.runnables import RunnablePassthrough
from fastapi.templating import Jinja2Templates

load_dotenv()

router = APIRouter()

# -------- GLOBAL SETUP -------- #

# Embeddings
embeddings = HuggingFaceEmbeddings(
    model_name="sentence-transformers/all-MiniLM-L6-v2"
)

# Connect to existing Pinecone index
vectorstore = PineconeVectorStore(
    index_name="rag-langchain-index",
    embedding=embeddings,
    pinecone_api_key=os.getenv("PINECONE_API_KEY")
)

retriever = vectorstore.as_retriever(search_kwargs={"k": 3})

# LLM
llm = ChatCohere(
    model="command-r-08-2024",  # or see options below
    temperature=0.2
)

# -------- CUSTOM PROMPT -------- #

prompt = ChatPromptTemplate.from_template("""
You are a professional medical first aid assistant.

Instructions:
- Answer ONLY using the provided context.
- Do NOT use outside knowledge.
- If the answer is not in the context, say:
  "I don't have enough information in the provided document."
- Keep the answer clear and structured.
- Use bullet points if helpful.

Context:
{context}

Question:
{question}

Answer:
""")

# -------- HELPER: format retrieved docs -------- #

def format_docs(docs):
    return "\n\n".join(doc.page_content for doc in docs)

# -------- LCEL RAG Chain -------- #

rag_chain = (
    {
        "context": retriever | format_docs,
        "question": RunnablePassthrough()
    }
    | prompt
    | llm
    | StrOutputParser()
)

# -------- API ENDPOINT -------- #
templates = Jinja2Templates(directory="forms")

@router.post("/first-aid-query")
async def first_aid_query(request: Request, query: str = Form(...)):

    # Run chain
    answer = await asyncio.to_thread(rag_chain.invoke, query)

    # Fetch source docs separately
    source_docs = await asyncio.to_thread(retriever.invoke, query)



    return templates.TemplateResponse( 
        "FAragmodel.html",
        {
        "request": request,
        "answer": answer,
        "query": query,
        "sources": [doc.metadata for doc in source_docs]
    }
    )



@router.get("/FirstAidModel", response_class=HTMLResponse)
def first_aid_model_page(request: Request):
    return templates.TemplateResponse("FAragmodel.html", {"request": request})