from setuptools import setup

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

with open("requirements.txt", "r", encoding="utf-8") as fh:
    install_requires = [line.strip() for line in fh if line.strip() and not line.startswith('#')]

setup(
    name="crucible-cli",
    version="0.1.0",
    author="Your Name", # Replace with your name
    author_email="your.email@example.com", # Replace with your email
    description="A powerful CLI for creating, managing, and tearing down isolated, ephemeral development environments.",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/your-org/crucible", # Replace with your project's URL
    # For a single script file at the root, use py_modules instead of packages
    py_modules=['crucible'],
    classifiers=[
        "Programming Language :: Python :: 3",
        "License :: OSI Approved :: MIT License", # Assuming MIT License
        "Operating System :: OS Independent",
        "Development Status :: 3 - Alpha",
        "Intended Audience :: Developers",
        "Topic :: Software Development :: Build Tools",
        "Topic :: System :: Installation/Setup",
        "Topic :: Utilities"
    ],
    python_requires='>=3.8',
    install_requires=install_requires,
    entry_points={
        'console_scripts': [
            'crucible = crucible:app', # Assumes 'crucible.py' at root and 'app' is the Typer object
        ],
    },
)
