import argparse
import sys
import os
from config import load_config, ConfigFileNotFoundError, InvalidConfigError

# Placeholder for core logic - these would ideally move to other modules later
def _create_env(config: dict):
    """Simulates creating an environment based on the loaded configuration."""
    print(f"Creating environment...")
    print(f"  Name: {config.get('environment', {}).get('name', 'default-env')}")
    print(f"  Type: {config.get('environment', {}).get('type', 'local')}")
    print(f"  Dependencies: {config.get('environment', {}).get('dependencies', [])}")
    print("  ... environment setup logic would go here ...")
    print("Environment created successfully!")

def _destroy_env(env_name: str):
    """Simulates destroying an environment."""
    print(f"Destroying environment '{env_name}'...")
    print("  ... environment teardown logic would go here ...")
    print("Environment destroyed.")

def _enter_shell(env_name: str):
    """Simulates entering an environment's shell."""
    print(f"Entering shell for environment '{env_name}'...")
    print("  ... spawning shell process ...")
    # Example: os.system(f"bash --rcfile /path/to/env_rc")
    print("Exiting shell.")

def main():
    parser = argparse.ArgumentParser(
        description="Crucible CLI: Create, manage, and tear down ephemeral development environments."
    )
    parser.add_argument(
        "command",
        choices=["create", "destroy", "shell", "run"],
        help="Command to execute: create, destroy, shell, or run a command."
    )
    parser.add_argument(
        "--config",
        "-c",
        default="crucible.yaml",
        help="Path to the environment configuration file (default: crucible.yaml)."
    )
    parser.add_argument(
        "--name",
        "-n",
        help="Name of the environment to operate on (defaults to name in config or 'default-env')."
    )
    parser.add_argument(
        "remainder",
        nargs=argparse.REMAINDER,
        help="Additional arguments passed to the executed command (for 'run' command)."
    )

    args = parser.parse_args()

    # Load configuration using the new config module
    environment_config = {}
    try:
        environment_config = load_config(args.config)
        # Handle environment name priority: CLI arg > config file > default
        env_name_from_config = environment_config.get('environment', {}).get('name')
        if args.name and env_name_from_config and args.name != env_name_from_config:
            print(f"Warning: Environment name '{args.name}' provided via CLI conflicts "
                  f"with name '{env_name_from_config}' in config. Using CLI provided name.", file=sys.stderr)
            environment_config['environment']['name'] = args.name
        elif args.name and not env_name_from_config:
            if 'environment' not in environment_config:
                environment_config['environment'] = {}
            environment_config['environment']['name'] = args.name
        elif not args.name and env_name_from_config:
            args.name = env_name_from_config
        else: # No name in CLI or config
            args.name = 'default-env' # Fallback default

    except ConfigFileNotFoundError as e:
        if args.command == "create":
            print(f"Info: {e}. Proceeding with an empty (default) configuration for 'create' command.", file=sys.stderr)
            environment_config = {'environment': {'name': args.name if args.name else 'default-env'}} # Provide a minimal config
        else:
            print(f"Error: {e}. Cannot operate on an environment without a valid configuration.", file=sys.stderr)
            sys.exit(1)
    except InvalidConfigError as e:
        print(f"Error: {e}", file=sys.stderr)
        sys.exit(1)
    except Exception as e:
        print(f"An unexpected error occurred during config loading: {e}", file=sys.stderr)
        sys.exit(1)

    # Dispatch commands
    if args.command == "create":
        _create_env(environment_config)
    elif args.command == "destroy":
        if not args.name:
            print("Error: --name is required for 'destroy' command if not specified in config.", file=sys.stderr)
            sys.exit(1)
        _destroy_env(args.name)
    elif args.command == "shell":
        if not args.name:
            print("Error: --name is required for 'shell' command if not specified in config.", file=sys.stderr)
            sys.exit(1)
        _enter_shell(args.name)
    elif args.command == "run":
        if not args.name:
            print("Error: --name is required for 'run' command if not specified in config.", file=sys.stderr)
            sys.exit(1)
        command_to_run = " ".join(args.remainder)
        if not command_to_run:
            print("Error: 'run' command requires an additional command to execute.", file=sys.stderr)
            sys.exit(1)
        print(f"Running command '{command_to_run}' in environment '{args.name}'...")
        # Placeholder: execute command in environment
        print("Command executed (simulated).")
    else:
        parser.print_help()

if __name__ == "__main__":
    main()
