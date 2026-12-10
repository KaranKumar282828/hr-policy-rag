"""Step 1: read the raw document from the data folder."""

from pathlib import Path
from langchain_core.documents import Document
from hr_assistant import config



def load_document(file_path: str | Path = config.DATA_FILE_PATH) -> list[Document]:
    """Load a .txt file and return it as a list of LangChain Document objects."""
    
    with open(file_path, "r", encoding="utf-8") as f:
        text = f.read()
        
    documents = [Document(page_content=text, metadata={"source": str(file_path)})]
    return documents
