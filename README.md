# Permit to Work Validator

An AI agent that validates permit-to-work submissions against required conditions for mining site operations. Supports hot work and confined space entry permits.

The LLM assesses whether each submitted condition is satisfied. The approval decision is made deterministically in code — the LLM cannot approve a permit with an unsatisfied condition.

Built with Python, LangChain, and Claude (Anthropic).

## Setup

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

```bash
export ANTHROPIC_API_KEY=your-key
```

## Usage

```bash
python main.py data/sample_hot_work_permit.json
python main.py data/sample_confined_space_permit.json
```

The hot work sample is missing the fire watch condition and will be blocked. The confined space sample has all conditions satisfied and will be approved. Validation reports are written to `outputs/`.

## Adding your own permits

Create a JSON file following the structure in `data/`. Supported permit types: `hot_work`, `confined_space`.

## Project structure

```
main.py                              # entry point
agent/
  validator.py                       # validation logic and Pydantic models
  permit_types.py                    # required conditions per permit type
data/
  sample_hot_work_permit.json        # blocked: missing fire watch condition
  sample_confined_space_permit.json  # approved: all conditions satisfied
outputs/                             # validation reports (git-ignored)
```
