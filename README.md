# Crucible

A powerful CLI for creating, managing, and tearing down isolated, ephemeral development environments from source code.
It allows developers to quickly spin up, experiment within, and dispose of self-contained project workspaces.

## Features

*   **Declarative Environment Definition**: Define dependencies, setup scripts, exposed ports, and cleanup procedures in a simple configuration file (e.g., YAML).
*   **Resource Isolation**: Utilizes lightweight OS-level isolation (e.g., cgroups, namespaces on Linux; virtual environments on all OS) to contain processes and resources.
*   **Cross-Language/Runtime Support**: Abstract away the underlying runtime (Python, Node.js, Go, Java, etc.) to manage environments uniformly through a plugin architecture.
*   **Environment Snapshotting & Restoration**: Capture the state of an environment, including installed dependencies and working directory changes, and restore it later.
*   **Interactive Shell & Command Execution**: Seamlessly enter an environment's shell or execute commands within it.
*   **Remote Execution & Sync**: Ability to sync local code changes to a remote ephemeral environment (e.g., a cloud instance) and execute commands there.
*   **Dependency Resolution & Caching**: Intelligent caching of resolved dependencies and installed packages to speed up environment creation.

## Installation

1.  Clone the repository:
    ```bash
    git clone https://github.com/your-org/crucible.git
    cd crucible
    ```

2.  (Recommended) Create and activate a Python virtual environment:
    ```bash
    python3 -m venv .venv
    source .venv/bin/activate
    ```

3.  Install core dependencies:
    ```bash
    pip install -r requirements.txt
    ```

4.  Install the package in editable mode for development:
    ```bash
    pip install -e .
    ```

## Usage

Initialize a new `crucible.yaml` environment configuration file in the current directory:
```bash
crucible init
```

Bring up and prepare an environment based on `crucible.yaml`:
```bash
crucible up
```

Enter an interactive shell within the active environment:
```bash
crucible shell
```

Execute a command directly within the active environment:
```bash
crucible exec "python -c 'import sys; print(sys.version)'"
```

Tear down and clean up the active environment:
```bash
crucible down
```

List all configured or active environments:
```bash
crucible list
```

For more commands and options:
```bash
crucible --help
```
