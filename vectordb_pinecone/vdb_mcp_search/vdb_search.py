

from pinecone import Pinecone
from langchain_google_genai import GoogleGenerativeAIEmbeddings
from langchain_core.documents import Document
from os import getenv

index_name = 'recipes-vectordb'
dimension = 768

def search_recipe_vdb(query:str):#,filter:str):
    pc = Pinecone()

    index = pc.Index(index_name)
    query_embedding = GoogleGenerativeAIEmbeddings(model="gemini-embedding-001",task_type='RETRIEVAL_QUERY')
    query_vector = query_embedding.embed_query(query,output_dimensionality=dimension)

    results = index.query(
        vector=query_vector,
        top_k=3,
       # filter={"index_ref": {"$eq": filter}},
        include_metadata=True,
        include_values=False
    )

    return [Document(match['metadata']['text']) for match in results['matches']]
    
        