from typing import List, Dict, Any, Optional
from pinecone import Pinecone
from src.config.settings import settings
from src.utils.logging_utils import logger


class PineconeVectorDB:
    """Pinecone vector database handler"""
    
    def __init__(self):
        logger.info("Initializing Pinecone...")
        try:
            self.pc = Pinecone(api_key=settings.PINECONE_API_KEY)
            self._ensure_index_exists()
            self.index = self.pc.Index(settings.PINECONE_INDEX_NAME)
            logger.info(f"Connected to Pinecone index: {settings.PINECONE_INDEX_NAME}")
            
        except Exception as e:
            logger.error(f"Failed to initialize Pinecone: {e}")
            raise
    
    def _ensure_index_exists(self):
        """Create Pinecone index if it doesn't exist"""
        try:
            # List existing indexes
            indexes = self.pc.list_indexes()
            index_names = [idx["name"] for idx in indexes.indexes] if hasattr(indexes, 'indexes') else [idx.get("name") for idx in indexes]
            
            if settings.PINECONE_INDEX_NAME not in index_names:
                logger.info(f"Creating Pinecone index: {settings.PINECONE_INDEX_NAME}")
                self.pc.create_index(
                    name=settings.PINECONE_INDEX_NAME,
                    dimension=settings.PINECONE_DIMENSION,
                    metric=settings.PINECONE_METRIC,
                    spec={
                        "serverless": {
                            "cloud": "aws",
                            "region": "us-east-1"
                        }
                    }
                )
                logger.info(f"Index {settings.PINECONE_INDEX_NAME} created successfully")
            else:
                logger.info(f"Index {settings.PINECONE_INDEX_NAME} already exists")
        except Exception as e:
            logger.warning(f"Could not ensure index exists: {e}")
            # Don't fail here, might be permission issue
    
    def upsert_vectors(self, vectors: List[Dict[str, Any]], batch_size: int = 100) -> int:
        total_upserted = 0
        for i in range(0, len(vectors), batch_size):
            batch = vectors[i : i + batch_size]
            try:
                self.index.upsert(vectors=batch)
                total_upserted += len(batch)
                logger.debug(f"Upserted batch {i // batch_size + 1}: {len(batch)} vectors")
                
            except Exception as e:
                logger.error(f"Failed to upsert batch: {e}")
        
        logger.info(f"Total vectors upserted: {total_upserted}")
        return total_upserted
    
    def query(
        self, 
        query_vector: List[float], 
        top_k: int = 5,
        metadata_filter: Optional[Dict[str, Any]] = None
    ) -> List[Dict[str, Any]]:
        try:
            results = self.index.query(
                vector=query_vector,
                top_k=top_k,
                include_metadata=True,
                filter=metadata_filter
            )
            formatted_results = []
            for match in results.get('matches', []):
                formatted_results.append({
                    'id': match.get('id'),
                    'score': match.get('score'),
                    'metadata': match.get('metadata', {})
                })
            return formatted_results
            
        except Exception as e:
            logger.error(f"Query failed: {e}")
            return []
    
    def delete_vectors(self, vector_ids: List[str]) -> int:
        try:
            self.index.delete(ids=vector_ids)
            logger.info(f"Deleted {len(vector_ids)} vectors")
            return len(vector_ids)
        except Exception as e:
            logger.error(f"Failed to delete vectors: {e}")
            return 0
    
    def get_index_stats(self) -> Dict[str, Any]:
        try:
            stats = self.index.describe_index_stats()
            logger.debug(f"Index stats: {stats}")
            return stats
        except Exception as e:
            logger.error(f"Failed to get index stats: {e}")
            return {}


# Global instance
pinecone_db = None


def get_pinecone_db() -> PineconeVectorDB:
    """Get or create Pinecone instance"""
    global pinecone_db
    if pinecone_db is None:
        pinecone_db = PineconeVectorDB()
    return pinecone_db
