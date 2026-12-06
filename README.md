## Setup

Install dependencies:

```bash
pip install groq
```

### 1. Set your Groq API key

```bash
export GROQ_API_KEY="your_key"        # Windows PowerShell: $env:GROQ_API_KEY="your_key"
```

### 2. Run the experiments

Writes output JSON files to `outputs/`:

```bash
python run_experiments.py
```

### 3. Compare results with gold labels

```bash
python compare_results.py
```
