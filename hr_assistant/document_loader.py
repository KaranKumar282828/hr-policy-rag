"""Step 1: read the raw document from the data folder."""

from pathlib import Path
from langchain_core.documents import Document
from hr_assistant import config
from hr_assistant.logger import get_logger


logger = get_logger(__name__)



def load_document(file_path: str | Path = config.DATA_FILE_PATH) -> list[Document]:
    """Load a .txt file and return it as a list of LangChain Document objects."""
    logger.info("LOADING DOCUMENTS from document loader %s", file_path)
    with open(file_path, "r", encoding="utf-8") as f:
        text = f.read()
        
    documents = [Document(page_content=text, metadata={"source": str(file_path)})]
    logger.info("Loaded %d document(s)", len(documents))
    return documents
