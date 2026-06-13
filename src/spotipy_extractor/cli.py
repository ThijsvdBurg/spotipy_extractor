"""Command-line interface for spotipy_extractor."""

import argparse
import logging

logger = logging.getLogger(__name__)

from .core import extract_spotify_data

def main() -> int:
    """Main CLI entry point.
    
    Returns:
        Exit code (0 for success, non-zero for failure)
    """
    parser = argparse.ArgumentParser(
        description="Extract and analyze Spotify data",
        prog="spotipy-extractor",
    )
    
    parser.add_argument(
        "--version",
        action="version",
        version="%(prog)s 0.1.0",
    )
    
    parser.add_argument(
        "-v", "--verbose",
        action="store_true",
        help="Enable verbose logging",
    )
    
    # Add subcommands here as needed
    subparsers = parser.add_subparsers(dest="command", help="Available commands")
    
    # Example subcommand
    extract_parser = subparsers.add_parser("extract", help="Extract Spotify data")
    extract_parser.add_argument("--output", type=str, help="Output file path")
    
    args = parser.parse_args()
    
    if args.verbose:
        logging.basicConfig(level=logging.DEBUG)
    else:
        logging.basicConfig(level=logging.INFO)
    
    if not args.command:
        parser.print_help()
        return 0
    
    logger.info(f"Running command: {args.command}")
    if args.command == "extract":
        data = extract_spotify_data()
    
    return 0


if __name__ == "__main__":
    import sys
    sys.exit(main())
