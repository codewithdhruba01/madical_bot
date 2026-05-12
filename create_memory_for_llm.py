from langchain_community.document_loaders import PyPDFLoader, DirectoryLoader
from langchain.text_splitter import RecursiveCharacterTextSplitter
from langchain.embeddings import OpenAIEmbeddings



# Step 1 : load row PDFS

DATA_PATH = "data/"
def load_pdfs(data):
    loader = DirectoryLoader(data, glob="*.pdf", loader_cls=PyPDFLoader)

    documents = loader.load()
    return documents

# STEP 2 : Create Chunks
# Step 3 : Create Vector Embeddings
# STEP 4 : create embeddings in Faiss
