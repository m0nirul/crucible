import argparse
import sys
import logging
import os
from pathlib import Path
from typing import Dict, Callable

from config import EnvironmentConfig, DEFAULT_CRUCIBLE_CONFIG

# --- Logging Configuration ---
logging.basicConfig(level=logging.INFO, format='%(asctime)s - %(levelname)s - %(message)s')
logger = logging.getLogger('crucible')

# --- Core Environment Operations (Stubs for now) ---

def _create_environment(config: EnvironmentConfig, root_path: Path):
    """
    Creates an isolated development environment based on the provided configuration.
    """
    logger.info(f"Creating environment '{config.name}' ({config.runtime} v{config.version or 'latest'}) at {root_path}")
    logger.info("This is a placeholder for actual environment creation logic.")
    logger.info(f"Configuration details: {config}")

    # Example: Create a directory for the environment
    environment_dir = root_path / config.name
    environment_dir.mkdir(parents=True, exist_ok=True)
    logger.info(f"Created environment directory: {environment_dir}")

    # Example: Write a dummy environment manifest or config copy
    config_output_path = environment_dir / "crucible.yml"
    with open(config_output_path, "w") as f:
        f.write(config.to_yaml())
    logger.info(f"Saved environment config to: {config_output_path}")

    logger.info("Environment creation complete (placeholder).")


def _destroy_environment(name: str, root_path: Path):
    """
    Tears down an environment.
    """
    logger.info(f"Destroying environment '{name}' at {root_path}")
    env_path = root_path / name
    if env_path.exists():
        # In a real scenario, this would involve much more careful cleanup
        # e.g., stopping processes, unmounting, then removing.
        import shutil
        shutil.rmtree(env_path)
        logger.info(f"Removed environment directory: {env_path}")
    else:
        logger.warning(f"Environment '{name}' not found at {env_path}, skipping destruction.")
    logger.info("Environment destruction complete (placeholder).")

def _shell_into_environment(name: str, root_path: Path):
    """
    Spawns an interactive shell within the environment.
    """
    logger.info(f"Shelling into environment '{name}' at {root_path}")
    logger.warning("Interactive shell not yet implemented.")
    # In a real scenario, this would activate the environment's shell
    # e.g., subprocess.run(["bash", "--rcfile", env_path / ".bashrc"]) or similar
    # For now, just print a message and exit.
    print(f"Entering shell for '{name}'... (not yet implemented)")
    sys.exit(1)


def _list_environments(root_path: Path):
    """
    Lists all managed environments.
    """
    logger.info(f"Listing environments in {root_path}")
    environments = []
    if root_path.exists():
        for item in root_path.iterdir():
            if item.is_dir() and (item / "crucible.yml").exists():
                try:
                    config = EnvironmentConfig.from_yaml(str(item / "crucible.yml"))
                    environments.append(f"- {config.name} ({config.runtime} v{config.version or 'latest'}) at {item}")
                except Exception as e:
                    environments.append(f"- {item.name} (Error loading config: {e})")

    if environments:
        logger.info("\nManaged environments:")
        for env in environments:
            print(env)
    else:
        logger.info("No environments found.")


def _init_project(current_path: Path):
    """
    Initializes a new Crucible configuration file in the current directory.
    """
    config_file_path = current_path / "crucible.yml"
    if config_file_path.exists():
        logger.warning(f"'{config_file_path}' already exists. Skipping initialization.")
        return

    with open(config_file_path, "w") as f:
        f.write(DEFAULT_CRUCIBLE_CONFIG)
    logger.info(f"Initialized new Crucible configuration at '{config_file_path}'")
    logger.info("Edit 'crucible.yml' to define your environment.")


# --- CLI Dispatcher ---

class CrucibleCLI:
    """
    Main CLI class for Crucible operations.
    Organizes subcommands and their execution.
    """
    def __init__(self):
        self.parser = self._create_parser()
        self.environment_root = Path.home() / ".crucible"
        self.environment_root.mkdir(parents=True, exist_ok=True) # Ensure root exists

    def _create_parser(self) -> argparse.ArgumentParser:
        parser = argparse.ArgumentParser(
            prog="crucible",
            description="A powerful CLI for creating, managing, and tearing down "
                        "isolated, ephemeral development environments from source code.",
            formatter_class=argparse.RawTextHelpFormatter
        )

        parser.add_argument(
            "-v", "--verbose", action="store_true", help="Enable verbose output"
        )

        subparsers = parser.add_subparsers(
            dest="command",
            help="Available commands",
            required=True
        )

        # Init command
        init_parser = subparsers.add_parser(
            "init", help="Initialize a new crucible.yml in the current directory."
        )
        init_parser.set_defaults(func=self.handle_init)

        # Create command
        create_parser = subparsers.add_parser(
            "create", help="Create a new environment based on a configuration file."
        )
        create_parser.add_argument(
            "config_file",
            type=str,
            nargs="?", # Make it optional
            default="crucible.yml",
            help="Path to the environment configuration file (default: crucible.yml)."
        )
        create_parser.set_defaults(func=self.handle_create)

        # Destroy command
        destroy_parser = subparsers.add_parser(
            "destroy", help="Destroy an existing environment."
        )
        destroy_parser.add_argument(
            "name",
            type=str,
            help="Name of the environment to destroy."
        )
        destroy_parser.set_defaults(func=self.handle_destroy)

        # Shell command
        shell_parser = subparsers.add_parser(
            "shell", help="Enter an interactive shell within an environment."
        )
        shell_parser.add_argument(
            "name",
            type=str,
            help="Name of the environment to shell into."
        )
        shell_parser.set_defaults(func=self.handle_shell)

        # List command
        list_parser = subparsers.add_parser(
            "list", help="List all managed environments."
        )
        list_parser.set_defaults(func=self.handle_list)

        return parser

    def handle_init(self, args):
        """Handler for the 'init' command."""
        _init_project(Path.cwd())

    def handle_create(self, args):
        """Handler for the 'create' command."""
        try:
            config = EnvironmentConfig.from_yaml(args.config_file)
            _create_environment(config, self.environment_root)
        except (FileNotFoundError, ValueError) as e:
            logger.error(f"Error creating environment: {e}")
            sys.exit(1)

    def handle_destroy(self, args):
        """Handler for the 'destroy' command."""
        _destroy_environment(args.name, self.environment_root)

    def handle_shell(self, args):
        """Handler for the 'shell' command."""
        _shell_into_environment(args.name, self.environment_root)

    def handle_list(self, args):
        """Handler for the 'list' command."""
        _list_environments(self.environment_root)

    def run(self):
        """Parses arguments and dispatches to the appropriate command handler."""
        args = self.parser.parse_args()

        if args.verbose:
            logger.setLevel(logging.DEBUG)
            logger.debug("Verbose output enabled.")

        # The 'func' attribute is set by set_defaults for each subcommand
        if hasattr(args, 'func'):
            args.func(args)
        else:
            # This case should ideally be caught by required=True in subparser setup
            self.parser.print_help()


def main():
    cli = CrucibleCLI()
    cli.run()


if __name__ == "__main__":
    main()
