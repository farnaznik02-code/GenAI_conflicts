# GenAI Conflicts — Assignment 1 (Prompting)

This repository contains the reference (`gold/`) annotations, prompting experiment scripts, and model outputs for **Assignment 1: Detecting Scientific Conflicts with Prompting**.

## Project Structure

- `gold/`: Reference JSON files (`Nikjoo-pair1.json`, `Nikjoo-pair2.json`, `Nikjoo-pair3.json`) for the three paper pairs.
- `run_experiments.py`: Runs two prompting strategies (`zero_shot` and `few_shot_structured`) across all three paper pairs using the Groq API and saves JSON outputs to `outputs/`.
- `compare_results.py`: Compares the generated model outputs in `outputs/` against the reference files in `gold/`.
- `outputs/`: Generated JSON outputs for each pair and prompting strategy.

## Setup

Install dependencies:

```bash
pip install groq
```

### 1. Set your Groq API key

Use your own key (never commit it to the repository):

```bash
export GROQ_API_KEY="your_key"        # Windows PowerShell: $env:GROQ_API_KEY="your_key"
```

### 2. Run the experiments

Runs both prompting strategies (`zero_shot`, `few_shot_structured`) on all three pairs and writes the JSON outputs to `outputs/`:

```bash
python run_experiments.py
```

### 3. Compare outputs with the gold labels

```bash
python compare_results.py
```

The outputs from my runs are already included in `outputs/`, so the comparison can be run without an API key.
