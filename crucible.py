#!/usr/bin/env python

import argparse
import sys

def main():
    """Main entry point for the Crucible CLI."""
    parser = argparse.ArgumentParser(
        prog="crucible",
        description="A powerful CLI for creating, managing, and tearing down isolated, ephemeral development environments."
    )

    # Add a placeholder subcommand for now, to demonstrate structure
    subparsers = parser.add_subparsers(dest="command", help="Available commands")

    # Example: 'crucible create'
    create_parser = subparsers.add_parser("create", help="Create a new environment")
    create_parser.add_argument("name", type=str, help="Name for the new environment")
    create_parser.add_argument("--config", "-c", type=str, help="Path to the environment configuration file (e.g., .crucible.yaml)", default=".crucible.yaml")

    args = parser.parse_args()

    if args.command == "create":
        print(f"Creating environment '{args.name}' with config from '{args.config}' (not yet implemented).")
    elif args.command is None:
        parser.print_help()
    else:
        print(f"Error: Unknown command '{args.command}'.", file=sys.stderr)
        sys.exit(1)


if __name__ == "__main__":
    main()
