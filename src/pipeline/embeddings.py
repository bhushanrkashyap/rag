from typing import List, Dict, Any
import torch
from sentence_transformers import SentenceTransformer
from src.config.settings import settings
from src.utils.logging_utils import logger
from src.utils.helpers import timer_decorator
import uuid


class EmbeddingModel:
    """Local embedding model handler"""
    
    def __init__(self):
        """Initialize embedding model"""
        device = settings.EMBEDDING_DEVICE
        if device == "cuda" and not torch.cuda.is_available():
            logger.warning("CUDA is not available; falling back to CPU for embeddings")
            device = "cpu"

        logger.info(f"Loading embedding model: {settings.EMBEDDING_MODEL}")
        try:
            self.model = SentenceTransformer(
                settings.EMBEDDING_MODEL,
                device=device
            )
        except Exception as e:
            logger.error(f"Failed to load embedding model: {e}")
            raise
    
    @timer_decorator
    def embed_texts(self, texts: List[str]) -> List[List[float]]:
        try:
            embeddings = self.model.encode(
                texts,
                batch_size=settings.EMBEDDING_BATCH_SIZE,
                show_progress_bar=True,
                convert_to_tensor=False
            )
            logger.debug(f"Embedded {len(texts)} texts")
            return embeddings.tolist()
            
        except Exception as e:
            logger.error(f"Embedding failed: {e}")
            raise
    
    @timer_decorator
    def embed_text(self, text: str) -> List[float]:
        """Embed single text"""
        embedding = self.model.encode(text, convert_to_tensor=False)
        return embedding.tolist()


class EmbeddingPipeline:
    """Pipeline for chunking and embedding texts"""
    
    def __init__(self):
        """Initialize pipeline"""
        self.embedding_model = EmbeddingModel()
        logger.info("EmbeddingPipeline initialized")
    
    def process_documents(self, documents: List[Dict[str, str]]) -> List[Dict[str, Any]]:
        vectors = []
        for doc in documents:
            doc_id = doc.get('id', str(uuid.uuid4()))
            text = doc.get('text', '')
            metadata = doc.get('metadata', {})
            if not text:
                logger.warning(f"Document {doc_id} has no text")
                continue
            try:
                embedding = self.embedding_model.embed_text(text)
                vector_obj = {
                    'id': doc_id,
                    'values': embedding,
                    'metadata': {
                        'text': text[:1000],  # Store first 1000 chars
                        **metadata
                    }
                }
                
                vectors.append(vector_obj)
                
            except Exception as e:
                logger.error(f"Failed to process document {doc_id}: {e}")
        
        logger.info(f"Processed {len(vectors)} documents into embeddings")
        return vectors
    
    def embed_query(self, query: str) -> List[float]:
        """Embed user query"""
        return self.embedding_model.embed_text(query)


# Global instance
embedding_pipeline = None


def get_embedding_pipeline() -> EmbeddingPipeline:
    """Get or create embedding pipeline"""
    global embedding_pipeline
    if embedding_pipeline is None:
        embedding_pipeline = EmbeddingPipeline()
    return embedding_pipeline
