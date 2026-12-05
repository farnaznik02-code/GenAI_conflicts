# GenAI Conflicts — Assignment 1 (Prompting)

This repository contains the reference (`gold/`) annotations, prompting experiment scripts, and model outputs for **Assignment 1: Detecting Scientific Conflicts with Prompting**.

## Project Structure

- `gold/`: Reference JSON files (`Nikjoo-pair1.json`, `Nikjoo-pair2.json`, `Nikjoo-pair3.json`) for the three paper pairs.
- `run_experiments.py`: Runs two prompting strategies (`zero_shot` and `few_shot_structured`) across all three paper pairs using the Groq API and saves JSON outputs to `outputs/`.
- `compare_results.py`: Compares the generated model outputs in `outputs/` against the reference files in `gold/`.
- `outputs/`: Generated JSON outputs for each pair and prompting strategy.

## Setup

1. Install the required dependency:
   ```bash
   pip install groq