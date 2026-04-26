# Permit to Work Validator

An AI agent that validates permit-to-work submissions against required conditions for mining site operations. The model assesses evidence; the approval decision is made deterministically in code.

## The Problem

Permits are completed under time pressure. A shutdown window is closing, crews are waiting, and a supervisor is managing multiple jobs at once. In that environment, conditions get missed — not through negligence, but through the kind of ordinary human error that time pressure produces. A missed condition on a confined space entry permit can have fatal consequences.

## How It Works

1. **Receives** a permit submission with type, location, and evidence submitted against each required condition
2. **Assesses** each condition individually using Claude with Pydantic structured output (`satisfied: true/false` per condition)
3. **Computes** the approval decision in code: `approved = all(c.satisfied for c in assessment.conditions)`
4. **Outputs** a per-condition validation report to Excel

The model cannot approve a permit. It can only assess conditions. The binary decision is made by the code, which means an unsatisfied condition always blocks approval — regardless of how the evidence is phrased.

## Supported Permit Types

- Hot work (welding, grinding, cutting)
- Confined space entry

## Tech Stack

Python · Claude (Anthropic) · LangChain · Pydantic · openpyxl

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

The hot work sample is missing the fire watch condition and will be blocked. The confined space sample satisfies all conditions and will be approved. Validation reports are written to `outputs/`.

## Adding Your Own Permits

Create a JSON file following the structure in `data/`. The required conditions per permit type are defined in `agent/permit_types.py`.

## Project Structure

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
