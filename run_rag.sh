set -e

echo "🏛️  Supreme Court of India RAG System"
echo "======================================"
echo ""

# Step 0: Activate virtual environment
echo "📦 Activating environment..."
source .venv/bin/activate
export PYTHONUNBUFFERED=1

# Step 1: Create mock dataset
echo ""
echo "Step 1/3: Creating mock dataset (10 Supreme Court judgments)..."
python create_sample_data.py
DATASET_PATH="data/mock_judgments.csv"
echo ""

# Step 2: Create embeddings & ingest to Pinecone
echo "Step 2/3: Creating vector embeddings..."
echo "   Model: BAAI/bge-m3 (local, runs on your machine)"
echo "   Documents: Will be embedded and stored"
echo ""
python -m src.main --mode ingest --dataset-path "$DATASET_PATH"
echo ""

# Step 3: Start interactive query terminal
echo "Step 3/3: Starting interactive query terminal..."
echo "   Try queries like:"
echo "   - 'What is Article 21?'"
echo "   - 'Privacy rights'"
echo "   - 'Fundamental rights'"
echo "   - 'Bail provisions'"
echo ""
echo "Type 'help' for commands, 'exit' to quit"
echo ""
python -m src.main --mode cli

echo ""
echo "👋 Thank you for using SC RAG System!"
