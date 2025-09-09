"""
Python setup file for the project
"""
from setuptools import setup, find_packages

setup(
    name="marketing_analyst_helper",
    version="0.1.0",
    packages=find_packages(),
    install_requires=[
        "langchain>=0.1.0",
        "langchain-openai>=0.0.2",
        "langgraph>=0.0.20",
        "pandas",
        "matplotlib",
        "seaborn",
        "scikit-learn",
        "pydantic",
        "python-dotenv",
    ],
    python_requires=">=3.10",
)
