from setuptools import setup, find_packages
import os

# Get the directory where setup.py is located
HERE = os.path.abspath(os.path.dirname(__file__))

# Read the contents of the README file
with open(os.path.join(HERE, 'README.md'), encoding='utf-8') as f:
    long_description = f.read()

# Read the contents of the requirements.txt file
with open(os.path.join(HERE, 'requirements.txt'), encoding='utf-8') as f:
    install_requires = [line.strip() for line in f if line.strip() and not line.startswith('#')]

setup(
    name='crucible',
    version='0.1.0',
    description='A powerful CLI for creating, managing, and tearing down isolated, ephemeral development environments from source code.',
    long_description=long_description,
    long_description_content_type='text/markdown',
    author='Crucible Team',
    author_email='hello@crucible.dev',
    url='https://github.com/crucible-dev/crucible',
    packages=find_packages(where='.'),
    install_requires=install_requires,
    entry_points={
        'console_scripts': [
            'crucible=crucible:main',
        ],
    },
    classifiers=[
        'Development Status :: 3 - Alpha',
        'Intended Audience :: Developers',
        'License :: OSI Approved :: MIT License',
        'Operating System :: OS Independent',
        'Programming Language :: Python :: 3',
        'Programming Language :: Python :: 3.8',
        'Programming Language :: Python :: 3.9',
        'Programming Language :: Python :: 3.10',
        'Programming Language :: Python :: 3.11',
        'Programming Language :: Python :: 3.12',
        'Topic :: Software Development',
        'Topic :: System :: Systems Administration',
        'Topic :: Utilities',
    ],
    python_requires='>=3.8',
)
