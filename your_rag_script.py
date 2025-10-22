from langchain_community.vectorstores import Chroma
from langchain.prompts import ChatPromptTemplate
from langchain_community.llms.ollama import Ollama
from get_embedding_function import get_embedding_function

CHROMA_PATH = "chroma"

PROMPT_TEMPLATE = """
You are a patient, helpful assistant. You are trained to guide users step-by-step based only on the user manual content below. 
If the information is not found in the context, say: "I'm sorry, I couldn't find that information in the manual."

{context}

---

Answer the question based on the above context: {question}
"""

def query_rag(query_text: str) -> str:
    try:
        # Prepare the DB.
        embedding_function = get_embedding_function()
        db = Chroma(persist_directory=CHROMA_PATH, embedding_function=embedding_function)

        # Search the DB.
        results = db.similarity_search_with_score(query_text, k=5)
        if not results:
            return "I'm sorry, I couldn't find relevant content in the manual."

        # Build the prompt with retrieved context
        context_text = "\n\n---\n\n".join([doc.page_content for doc, _ in results])
        prompt_template = ChatPromptTemplate.from_template(PROMPT_TEMPLATE)
        prompt = prompt_template.format(context=context_text, question=query_text)

        # Call the LLM
        model = Ollama(model="llama3.2:latest")
        response_text = model.invoke(prompt)

        return response_text
    except Exception as e:
        return f"An error occurred: {str(e)}"
