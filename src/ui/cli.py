"""
Command Line Interface
Interactive CLI for the multi-agent research system.
"""

import asyncio
import sys
from typing import Dict, Any
import yaml
import logging
from pathlib import Path

# TODO: You should import your orchestrator and safety manager

class CLI:
    """
    Command-line interface for the research assistant.

    TODO: YOUR CODE HERE
    - Implement interactive prompt loop
    - Display agent traces clearly
    - Show citations and sources
    - Indicate safety events (blocked/sanitized)
    - Handle user commands (help, quit, clear, etc.)
    - Format output nicely
    """

    def __init__(self, config_path: str = "config.yaml"):
        """
        Initialize CLI.

        Args:
            config_path: Path to configuration file
        """
        # Load configuration
        with open(config_path, 'r') as f:
            self.config = yaml.safe_load(f)

        # Setup logging
        self._setup_logging()

        # TODO: Initialize orchestrator
        # self.orchestrator = AgentOrchestrator(self.config)

        # TODO: Initialize safety manager
        # self.safety_manager = SafetyManager(self.config.get("safety", {}))

        self.running = True

    def _setup_logging(self):
        """Setup logging configuration."""
        log_config = self.config.get("logging", {})
        log_level = log_config.get("level", "INFO")
        log_format = log_config.get(
            "format",
            "%(asctime)s - %(name)s - %(levelname)s - %(message)s"
        )

        logging.basicConfig(
            level=getattr(logging, log_level),
            format=log_format
        )

    async def run(self):
        """
        Main CLI loop.

        TODO: YOUR CODE HERE
        - Implement interactive loop
        - Handle user input
        - Process queries through orchestrator
        - Display results
        - Handle errors gracefully
        """
        self._print_welcome()

        while self.running:
            try:
                # Get user input
                query = input("\nEnter your research query (or 'help' for commands): ").strip()

                if not query:
                    continue

                # Handle commands
                if query.lower() in ['quit', 'exit', 'q']:
                    self._print_goodbye()
                    break
                elif query.lower() == 'help':
                    self._print_help()
                    continue
                elif query.lower() == 'clear':
                    self._clear_screen()
                    continue
                elif query.lower() == 'stats':
                    self._print_stats()
                    continue

                # Process query
                print("\nProcessing your query...")
                # TODO: Process through orchestrator
                # result = await self.orchestrator.process_query(query)
                # self._display_result(result)

                # Placeholder
                print("TODO: Implement orchestrator integration")

            except KeyboardInterrupt:
                print("\n\nInterrupted by user.")
                self._print_goodbye()
                break
            except Exception as e:
                print(f"\nError: {e}")
                logging.exception("Error in CLI loop")

    def _print_welcome(self):
        """Print welcome message."""
        print("=" * 70)
        print(f"  {self.config['system']['name']}")
        print(f"  Topic: {self.config['system']['topic']}")
        print("=" * 70)
        print("\nWelcome! Ask me anything about your research topic.")
        print("Type 'help' for available commands, or 'quit' to exit.\n")

    def _print_help(self):
        """Print help message."""
        print("\nAvailable commands:")
        print("  help    - Show this help message")
        print("  clear   - Clear the screen")
        print("  stats   - Show system statistics")
        print("  quit    - Exit the application")
        print("\nOr enter a research query to get started!")

    def _print_goodbye(self):
        """Print goodbye message."""
        print("\nThank you for using the Multi-Agent Research Assistant!")
        print("Goodbye!\n")

    def _clear_screen(self):
        """Clear the terminal screen."""
        import os
        os.system('clear' if os.name == 'posix' else 'cls')

    def _print_stats(self):
        """
        Print system statistics.

        TODO: YOUR CODE HERE Implement statistics display
        """
        print("\nSystem Statistics:")
        print("  Queries processed: N/A")
        print("  Safety events: N/A")
        # TODO: Get actual stats from orchestrator and safety manager

    def _display_result(self, result: Dict[str, Any]):
        """
        Display query result.

        TODO: YOUR CODE HERE
        - Format response nicely
        - Show citations
        - Display agent traces
        - Indicate safety events
        - Use colors/formatting if available
        """
        print("\n" + "=" * 70)
        print("RESPONSE")
        print("=" * 70)

        # Check for errors
        if "error" in result:
            print(f"\nError: {result['error']}")
            return

        # Display response
        response = result.get("response", "")
        print(f"\n{response}\n")

        # Display citations
        citations = result.get("citations", [])
        if citations:
            print("\n" + "-" * 70)
            print("CITATIONS")
            print("-" * 70)
            for i, citation in enumerate(citations, 1):
                print(f"[{i}] {citation}")

        # Display metadata
        metadata = result.get("metadata", {})
        if metadata:
            print("\n" + "-" * 70)
            print("METADATA")
            print("-" * 70)
            print(f"Sources used: {metadata.get('num_sources', 0)}")
            print(f"Quality score: {metadata.get('critique_score', 0):.2f}")

        # Display agent traces if available
        if self._should_show_traces():
            self._display_agent_traces(metadata.get("agent_traces", {}))

        print("=" * 70 + "\n")

    def _should_show_traces(self) -> bool:
        """Check if agent traces should be displayed."""
        # TODO: Add config option or user preference
        return False

    def _display_agent_traces(self, traces: Dict[str, Any]):
        """
        Display agent execution traces.

        TODO: YOUR CODE HERE Format agent traces for display
        """
        print("\n" + "-" * 70)
        print("AGENT TRACES")
        print("-" * 70)

        for agent_name, actions in traces.items():
            print(f"\n{agent_name.upper()}:")
            for action in actions:
                action_type = action.get("action_type", "unknown")
                details = action.get("details", {})
                print(f"  - {action_type}: {details}")


def main():
    """Main entry point for CLI."""
    import argparse

    parser = argparse.ArgumentParser(
        description="Multi-Agent Research Assistant CLI"
    )
    parser.add_argument(
        "--config",
        default="config.yaml",
        help="Path to configuration file"
    )

    args = parser.parse_args()

    # Run CLI
    cli = CLI(config_path=args.config)
    asyncio.run(cli.run())


if __name__ == "__main__":
    main()
