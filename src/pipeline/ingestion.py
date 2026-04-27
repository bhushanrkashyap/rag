import csv
import json
from pathlib import Path
from typing import List, Dict, Any
from src.pipeline.embeddings import get_embedding_pipeline
from src.pipeline.pinecone_db import get_pinecone_db
from src.utils.logging_utils import logger
import uuid


def load_csv_dataset(file_path: str) -> List[Dict[str, Any]]:
    documents = []
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            reader = csv.DictReader(f)
            for i, row in enumerate(reader):
                doc = {
                    'id': str(uuid.uuid4()),
                    'text': row.get('judgment', ''),
                    'metadata': {
                        'case_number': row.get('case_number', ''),
                        'year': int(row.get('year', 0)) if row.get('year') else 0,
                        'petitioner': row.get('petitioner', ''),
                        'respondent': row.get('respondent', ''),
                        'outcome': row.get('outcome', ''),
                    }
                }
                if doc['text']:
                    documents.append(doc)
                if (i + 1) % 100 == 0:
                    logger.info(f"Loaded {i + 1} documents from CSV")
        logger.info(f"Total documents loaded from CSV: {len(documents)}")
        return documents
        
    except Exception as e:
        logger.error(f"Failed to load CSV dataset: {e}")
        raise


def load_json_dataset(file_path: str) -> List[Dict[str, Any]]:
    documents = []
    try:
        with open(file_path, 'r', encoding='utf-8') as f:
            content = f.read()
            try:
                data = json.loads(content)
                if isinstance(data, list):
                    for item in data:
                        doc = {
                            'id': item.get('id', str(uuid.uuid4())),
                            'text': item.get('text', item.get('judgment', '')),
                            'metadata': item.get('metadata', {})
                        }
                        if doc['text']:
                            documents.append(doc)
            except:
                for line in content.strip().split('\n'):
                    if line:
                        item = json.loads(line)
                        doc = {
                            'id': item.get('id', str(uuid.uuid4())),
                            'text': item.get('text', item.get('judgment', '')),
                            'metadata': item.get('metadata', {})
                        }
                        if doc['text']:
                            documents.append(doc)
        logger.info(f"Total documents loaded from JSON: {len(documents)}")
        return documents
        
    except Exception as e:
        logger.error(f"Failed to load JSON dataset: {e}")
        raise


def ingest_dataset(dataset_path: str) -> int:
    logger.info(f"Starting ingestion from: {dataset_path}")
    file_ext = Path(dataset_path).suffix.lower()
    if file_ext == '.csv':
        documents = load_csv_dataset(dataset_path)
    elif file_ext in ['.json', '.jsonl']:
        documents = load_json_dataset(dataset_path)
    else:
        logger.error(f"Unsupported file format: {file_ext}")
        return 0
    if not documents:
        logger.warning("No documents loaded")
        return 0
    embedding_pipeline = get_embedding_pipeline()
    pinecone_db = get_pinecone_db()
    logger.info(f"Processing {len(documents)} documents...")
    vectors = embedding_pipeline.process_documents(documents)
    if not vectors:
        logger.error("No vectors generated")
        return 0
    logger.info(f"Upserting {len(vectors)} vectors to Pinecone...")
    upserted = pinecone_db.upsert_vectors(vectors)
    logger.info(f"Ingestion complete: {upserted} documents indexed")
    return upserted
