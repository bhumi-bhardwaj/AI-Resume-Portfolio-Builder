"""
AI Resume & Portfolio Builder
Setup and installation script
"""
from setuptools import setup, find_packages

setup(
    name="ai-resume-portfolio-builder",
    version="1.0.0",
    description="AI-powered resume, cover letter, and portfolio builder for students",
    packages=find_packages(),
    python_requires=">=3.9",
    install_requires=[
        "fastapi>=0.104.0",
        "uvicorn[standard]>=0.24.0",
        "python-multipart>=0.0.6",
        "pydantic>=2.5.0",
        "python-dotenv>=1.0.0",
        "jinja2>=3.1.2",
        "aiofiles>=23.2.0",
    ],
)
