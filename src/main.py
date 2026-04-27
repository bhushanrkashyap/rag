import argparse
import sys
from src.config.settings import settings
from src.utils.logging_utils import logger


def main():
    parser = argparse.ArgumentParser(
        description="Supreme Court of India Judgments RAG System"
    )
    
    parser.add_argument(
        '--mode',
        choices=['cli', 'ingest'],
        default='cli',
        help='Operation mode: cli (interactive), ingest (process documents)'
    )
    parser.add_argument(
        '--dataset-path',
        type=str,
        help='Path to dataset CSV or directory with PDFs'
    )
    parser.add_argument(
        '--debug',
        action='store_true',
        help='Enable debug logging'
    )
    
    args = parser.parse_args()
    try:
        settings.validate()
    except ValueError as e:
        logger.error(f"Configuration error: {e}")
        sys.exit(1)
    
    try:
        if args.mode == 'cli':
            from src.cli.terminal import run_cli
            run_cli()
        elif args.mode == 'ingest':
            if not args.dataset_path:
                logger.error("--dataset-path required for ingest mode")
                sys.exit(1)
            from src.pipeline.ingestion import ingest_dataset
            ingest_dataset(args.dataset_path)
    
    except KeyboardInterrupt:
        logger.info("Interrupted by user")
        sys.exit(0)
    except Exception as e:
        logger.error(f"Application error: {e}", exc_info=True)
        sys.exit(1)


if __name__ == "__main__":
    main()
