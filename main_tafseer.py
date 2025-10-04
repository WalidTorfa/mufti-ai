import pandas as pd
from langchain.document_loaders import DataFrameLoader
from langchain.embeddings import HuggingFaceEmbeddings
from langchain.vectorstores import FAISS, Chroma
# from langchain_community.embeddings import HuggingFaceHubEmbeddings
from langchain_openai import OpenAIEmbeddings
from langchain.embeddings.sentence_transformer import SentenceTransformerEmbeddings
import os

class mofasser:
    def __init__(self, embedding_model_name, data, device = 'mps', load_store = True):
        self.embedding_model_name = embedding_model_name
        self.device = device
        self.data = data
        self.df = pd.read_csv(data)
        self.loader = DataFrameLoader(self.df, page_content_column="tafseer")
        # self.embedding_function = SentenceTransformerEmbeddings(model_name=embedding_model_name,
        #                                                         model_kwargs={'device': self.device})
        self.embedding_function = OpenAIEmbeddings(model="text-embedding-3-large")
        if load_store:
            self.vector_store = FAISS.load_local(f"FAISS_vector_store", 
                                                 self.embedding_function,
                                                 allow_dangerous_deserialization=True)

    def create_vector_store(self, vector_store_type="FAISS"):
        documents = self.loader.load()  # to be used in RAG DB Building in Langchain
        if vector_store_type == "FAISS":
            self.vector_store = FAISS.from_documents(documents, self.embedding_function)
        elif vector_store_type == "Chroma":
            self.vector_store = Chroma.from_documents(documents, self.embedding_function) 
            
        self.db_path = f"{vector_store_type}_vector_store"
        self.vector_store.save_local(self.db_path)
    
    def load_vector_store(self, vector_store_type = "FAISS"):
        if vector_store_type == "FAISS":
            self.vector_store = FAISS.load_local(f"{vector_store_type}_vector_store", self.embedding_function)
        elif vector_store_type == "Chroma":
            self.vector_store = Chroma.load_local(f"{vector_store_type}_vector_store", self.embedding_function)
    
    def get_answer(self, query, with_score, k = 3):
        if with_score:
            output =  self.vector_store.similarity_search_with_score(query, k=k)
        elif not with_score:
            output = self.vector_store.similarity_search(query, k=k)
        
        ayat = [i.metadata["text"] for i in output]
        tafseer = [i.page_content for i in output]
        final_output = {"اية": ayat, 
                        "تفسير": tafseer}
        return final_output        
