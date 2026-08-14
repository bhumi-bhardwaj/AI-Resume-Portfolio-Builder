#!/usr/bin/env python3
"""
Quick start script for AI Resume & Portfolio Builder
"""
import subprocess
import sys
import os


def install_requirements():
    print("📦 Installing dependencies...")
    subprocess.check_call([sys.executable, "-m", "pip", "install", "-r", "requirements.txt"])


def create_env():
    if not os.path.exists(".env"):
        import shutil
        shutil.copy(".env.example", ".env")
        print("✅ Created .env file — please add your API keys!")
    else:
        print("✅ .env file already exists")


def start_server():
    print("\n🚀 Starting AI Resume & Portfolio Builder...")
    print("📍 App will be available at: http://localhost:8000")
    print("📚 API Docs: http://localhost:8000/api/docs")
    print("\nPress Ctrl+C to stop\n")
    os.system(f"{sys.executable} -m uvicorn main:app --reload --host 0.0.0.0 --port 8000")


if __name__ == "__main__":
    import argparse
    parser = argparse.ArgumentParser(description="AI Resume & Portfolio Builder")
    parser.add_argument("--install", action="store_true", help="Install dependencies first")
    args = parser.parse_args()

    if args.install:
        install_requirements()

    create_env()
    start_server()
