from dataclasses import dataclass, field
from typing import List, Dict, Any, Optional
import yaml
import os

@dataclass
class EnvironmentConfig:
    """
    Declarative configuration for a Crucible environment.
    """
    name: str
    runtime: str = "python"  # Default runtime, e.g., python, node, go, java
    version: Optional[str] = None # Specific runtime version (e.g., "3.9", "16")
    dependencies: List[str] = field(default_factory=list) # e.g., ["requests", "numpy"] or ["express", "lodash"]
    setup_scripts: List[str] = field(default_factory=list) # Commands to run after dependencies are installed
    exposed_ports: List[int] = field(default_factory=list) # Ports to expose for external access
    cleanup_procedures: List[str] = field(default_factory=list) # Commands to run before environment destruction
    working_directory: Optional[str] = None # Directory within the environment
    env_vars: Dict[str, str] = field(default_factory=dict) # Environment variables
    plugins: Dict[str, Any] = field(default_factory=dict) # Configuration for specific plugins

    @classmethod
    def from_yaml(cls, file_path: str) -> 'EnvironmentConfig':
        """
        Loads environment configuration from a YAML file.
        """
        if not os.path.exists(file_path):
            raise FileNotFoundError(f"Configuration file not found: {file_path}")

        with open(file_path, 'r') as f:
            data = yaml.safe_load(f)

        # Basic validation for required fields
        if 'name' not in data:
            raise ValueError("Configuration must specify an 'name' for the environment.")
        if 'runtime' not in data: # Added runtime as a required field based on project description
            raise ValueError("Configuration must specify a 'runtime' for the environment.")

        # Filter out unknown fields to avoid TypeError with dataclass __init__
        # Or, more safely, explicitly pass known fields to the constructor.
        valid_keys = {f.name for f in dataclass.__init__.__wrapped__.__annotations__.values() if isinstance(f, type) and issubclass(f, type(None)) is False or f is type(None)}
        config_data = {k: v for k, v in data.items() if k in cls.__annotations__}

        return cls(**config_data)

    def to_yaml(self) -> str:
        """
        Dumps the environment configuration to a YAML string.
        """
        data = self.__dict__.copy()
        # Remove fields that might be empty and undesirable in output YAML, or handle defaults
        for k, v in list(data.items()):
            if (isinstance(v, list) and not v) or \
               (isinstance(v, dict) and not v) or \
               v is None:
                del data[k]
        return yaml.dump(data, sort_keys=False)

# Add a default config file example, useful for README or quick start
DEFAULT_CRUCIBLE_CONFIG = """
name: my-dev-environment
runtime: python
version: "3.10"
dependencies:
  - requests
  - rich
setup_scripts:
  - pip install -e .
  - python manage.py migrate
exposed_ports:
  - 8000
cleanup_procedures:
  - rm -rf __pycache__
env_vars:
  DJANGO_SETTINGS_MODULE: myproject.settings.development
plugins: # Example plugin configuration
  docker: # If using a Docker-based plugin
    image: "my-custom-image:latest"
    volume_mounts:
      - "./data:/app/data"
"""
