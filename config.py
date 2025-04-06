import os
import yaml
from typing import Dict, Any

class ConfigError(Exception):
    """Base exception for configuration errors."""
    pass

class ConfigFileNotFoundError(ConfigError):
    """Raised when the specified configuration file does not exist."""
    pass

class InvalidConfigError(ConfigError):
    """Raised when the configuration file is syntactically or semantically invalid."""
    pass

def load_config(path: str) -> Dict[str, Any]:
    """
    Loads and parses a Crucible environment configuration from a YAML file.

    Args:
        path: The path to the configuration file (e.g., 'crucible.yaml').

    Returns:
        A dictionary representing the loaded configuration.

    Raises:
        ConfigFileNotFoundError: If the file does not exist.
        InvalidConfigError: If the file content is not valid YAML or fails basic validation.
    """
    if not os.path.exists(path):
        raise ConfigFileNotFoundError(f"Configuration file not found: {path}")

    try:
        with open(path, 'r') as f:
            config_data = yaml.safe_load(f)
        if not isinstance(config_data, dict):
            raise InvalidConfigError(f"Configuration file '{path}' must contain a YAML dictionary.")
        # Basic validation placeholder (can be expanded later)
        # validate_config(config_data)
        return config_data
    except yaml.YAMLError as e:
        raise InvalidConfigError(f"Error parsing YAML config file '{path}': {e}")
    except Exception as e:
        raise InvalidConfigError(f"An unexpected error occurred while loading config '{path}': {e}")
