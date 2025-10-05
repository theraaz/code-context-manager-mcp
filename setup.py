from setuptools import setup, find_packages

with open("README.md", "r", encoding="utf-8") as fh:
    long_description = fh.read()

setup(
    name="code-context-mcp",
    version="1.0.0",
    author="Code Context Manager",
    description="MCP server for intelligent code context management and semantic search",
    long_description=long_description,
    long_description_content_type="text/markdown",
    url="https://github.com/your-username/code-context-manager-mcp",
    packages=find_packages(),
    install_requires=[
        "mcp>=1.0.0",
        "numpy>=1.21.0",
        "sentence-transformers>=2.2.0",
        "redis>=4.2.0,<5.0.0",
    ],
    extras_require={
        "js": ["esprima>=4.0.0"],
        "sql": ["sqlparse>=0.4.0"],
    },
    entry_points={
        "console_scripts": [
            "code-context-mcp=code_context_mcp:main",
        ],
    },
    classifiers=[
        "Development Status :: 4 - Beta",
        "Intended Audience :: Developers",
        "License :: OSI Approved :: MIT License",
        "Operating System :: OS Independent",
        "Programming Language :: Python :: 3",
        "Programming Language :: Python :: 3.9",
        "Programming Language :: Python :: 3.10",
        "Programming Language :: Python :: 3.11",
        "Programming Language :: Python :: 3.12",
        "Topic :: Software Development :: Libraries :: Python Modules",
    ],
    python_requires=">=3.9",
    keywords="mcp code-search semantic-search embeddings redis",
)