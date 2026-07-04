"""
run.py — Entry Point
====================
The single command you run to execute the entire pipeline:

    python run.py

That's it. Everything else is handled by pipeline.py and its modules.
"""
from src.pipeline import run_pipeline

if __name__ == "__main__":
    run_pipeline()
