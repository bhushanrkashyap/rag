from typing import List, Dict, Any
from rich.console import Console
from rich.table import Table
from rich.panel import Panel
from rich.markdown import Markdown
from src.pipeline.embeddings import get_embedding_pipeline
from src.pipeline.pinecone_db import get_pinecone_db
from src.config.settings import settings
from src.utils.logging_utils import logger


class RAGTerminalCLI:
    def __init__(self):
        self.console = Console()
        self.embedding_pipeline = get_embedding_pipeline()
        self.pinecone_db = get_pinecone_db()
        logger.info("RAG Terminal CLI initialized")
    
    def display_welcome(self):
        welcome = """
        # 🏛️ Supreme Court of India Judgments RAG System
        
        **Query the legal database using natural language**
        
        - Type your question and press Enter
        - Type `exit` or `quit` to close
        - Type `help` for available commands
        """
        self.console.print(Panel(Markdown(welcome), expand=True, border_style="blue"))
    
    def display_help(self):
        help_text = """
        ### Available Commands:
        
        - `help` - Show this help message
        - `stats` - Show database statistics
        - `exit` or `quit` - Exit the application
        - Any other input will be treated as a query
        """
        self.console.print(Panel(Markdown(help_text), expand=False, border_style="cyan"))
    
    def display_stats(self):
        try:
            stats = self.pinecone_db.get_index_stats()
            self.console.print(Panel(
                f"📊 Database Statistics\n\n{stats}",
                border_style="green"
            ))
        except Exception as e:
            self.console.print(f"[red]Error fetching stats: {e}[/red]")
    
    def query(self, question: str) -> List[Dict[str, Any]]:
        try:
            with self.console.status("[bold blue]Processing query...[/bold blue]"):
                query_embedding = self.embedding_pipeline.embed_query(question)
                results = self.pinecone_db.query(
                    query_vector=query_embedding,
                    top_k=settings.TOP_K_RETRIEVAL
                )
            return results
            
        except Exception as e:
            logger.error(f"Query failed: {e}")
            self.console.print(f"[red]Error: {e}[/red]")
            return []
    
    def display_results(self, results: List[Dict[str, Any]], question: str):
        if not results:
            self.console.print("[yellow]No results found.[/yellow]")
            return
        self.console.print(f"\n[bold blue]Question:[/bold blue] {question}\n")
        
        # Create results table
        table = Table(title="Retrieved Judgments", show_header=True, header_style="bold magenta")
        table.add_column("Score", style="cyan", width=10)
        table.add_column("Document ID", style="green", width=20)
        table.add_column("Content Preview", style="white", width=60)
        table.add_column("Case Year", style="yellow", width=12)
        
        for i, result in enumerate(results, 1):
            score = result.get('score', 0)
            doc_id = result.get('id', 'Unknown')
            metadata = result.get('metadata', {})
            text_preview = metadata.get('text', '')[:80]
            case_year = metadata.get('year', 'N/A')
            score_display = f"{score*100:.1f}%"
            table.add_row(
                score_display,
                doc_id[:18] + "..." if len(doc_id) > 18 else doc_id,
                text_preview + "..." if len(metadata.get('text', '')) > 80 else text_preview,
                str(case_year)
            )
        self.console.print(table)
        if results:
            top_result = results[0]
            metadata = top_result.get('metadata', {})
            full_text = metadata.get('text', 'No content available')
            self.console.print(Panel(
                f"[bold cyan]Top Result Details:[/bold cyan]\n\n{full_text}",
                border_style="green",
                expand=True
            ))
    
    def run_interactive(self):
        self.display_welcome()
        while True:
            try:
                user_input = self.console.input("\n[bold cyan]Your query:[/bold cyan] ").strip()
                if user_input.lower() in ['exit', 'quit']:
                    self.console.print("[yellow]Goodbye![/yellow]")
                    break
                if user_input.lower() == 'help':
                    self.display_help()
                    continue
                if user_input.lower() == 'stats':
                    self.display_stats()
                    continue
                if not user_input:
                    continue
                results = self.query(user_input)
                self.display_results(results, user_input)
                
            except KeyboardInterrupt:
                self.console.print("\n[yellow]Interrupted by user. Goodbye![/yellow]")
                break
            except Exception as e:
                logger.error(f"Error in CLI loop: {e}")
                self.console.print(f"[red]An error occurred: {e}[/red]")


def run_cli():
    """Entry point for CLI"""
    try:
        cli = RAGTerminalCLI()
        cli.run_interactive()
    except Exception as e:
        logger.error(f"CLI failed: {e}")
        raise
