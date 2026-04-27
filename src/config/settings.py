import os
from dotenv import load_dotenv

load_dotenv()


class Settings:
    PINECONE_API_KEY: str = os.getenv("PINECONE_API_KEY", "")
    PINECONE_ENVIRONMENT: str = os.getenv("PINECONE_ENVIRONMENT", "")
    PINECONE_INDEX_NAME: str = os.getenv("PINECONE_INDEX_NAME", "sc-judgments")
    PINECONE_DIMENSION: int = int(os.getenv("PINECONE_DIMENSION", "384"))
    PINECONE_METRIC: str = os.getenv("PINECONE_METRIC", "cosine")
    EMBEDDING_MODEL: str = os.getenv("EMBEDDING_MODEL", "all-MiniLM-L6-v2")
    EMBEDDING_DEVICE: str = os.getenv("EMBEDDING_DEVICE", "cuda")
    EMBEDDING_BATCH_SIZE: int = int(os.getenv("EMBEDDING_BATCH_SIZE", "32"))
    TOP_K_RETRIEVAL: int = int(os.getenv("TOP_K_RETRIEVAL", "5"))
    RETRIEVAL_SCORE_THRESHOLD: float = float(os.getenv("RETRIEVAL_SCORE_THRESHOLD", "0.5"))
    KAGGLE_USERNAME: str = os.getenv("KAGGLE_USERNAME", "")
    KAGGLE_KEY: str = os.getenv("KAGGLE_KEY", "")
    GCP_PROJECT_ID: str = os.getenv("GCP_PROJECT_ID", "")
    GCS_BUCKET_NAME: str = os.getenv("GCS_BUCKET_NAME", "rag-sc-judgments")
    LOG_LEVEL: str = os.getenv("LOG_LEVEL", "INFO")
    DEBUG: bool = os.getenv("DEBUG", "false").lower() == "true"
    ENVIRONMENT: str = os.getenv("ENVIRONMENT", "development")
    SAMPLE_SIZE_FOR_TESTING: int = int(os.getenv("SAMPLE_SIZE_FOR_TESTING", "0"))
    
    def validate(self) -> bool:
        """Validate required settings"""
        errors = []
        
        if not self.PINECONE_API_KEY:
            errors.append("PINECONE_API_KEY is required")
        if not self.PINECONE_ENVIRONMENT:
            errors.append("PINECONE_ENVIRONMENT is required")
        
        if errors:
            raise ValueError("Configuration validation failed:\n" + "\n".join(errors))
        
        return True
    
    def to_dict(self) -> dict:
        """Convert to dict"""
        return {
            "embedding_model": self.EMBEDDING_MODEL,
            "pinecone_index": self.PINECONE_INDEX_NAME,
            "top_k_retrieval": self.TOP_K_RETRIEVAL,
            "environment": self.ENVIRONMENT,
        }


settings = Settings()
