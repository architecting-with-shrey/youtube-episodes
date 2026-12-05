# Episode 1: Fixing AI Slop — Production-Ready Python Research Agent

Companion codebase for Episode 1 of **Architecting With Shrey**:
> **I Built an AI Research Agent in 60 Seconds — Now Let's Fix Its 5 Fatal Flaws**

## The 5 Production Flaws Fixed in This Episode
1. **Hardcoded API Keys** -> Replaced with `python-dotenv` environment loading and startup validation.
2. **Unbounded `while True` Loops** -> Replaced with a deterministic `max_steps` budget (`AgentConfig`).
3. **Fragile `json.loads()` String Parsing** -> Replaced with OpenAI Structured Outputs enforced by **Pydantic** (`AgentStep`).
4. **Prompt Injection Vulnerability** -> Isolated untrusted search outputs inside `<untrusted_data>` XML delimiters with explicit system boundary instructions.
5. **Tightly Coupled Spaghetti Code** -> Split into modular `schemas.py`, `tools.py`, `orchestrator.py`, and `main.py` with request timeouts, exponential backoff retries, and cumulative token tracking.

## Setup & Running

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# Add your OPENAI_API_KEY in .env
```

### 1. Run the Broken Prototype
```bash
python 01_ai_prototype_broken/agent.py
```

### 2. Run the Production-Refactored Agent
```bash
python 02_production_refactored/main.py
```
