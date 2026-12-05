# Architecting With Shrey — Official Code Repository

Companion code, broken prototypes, and production-hardened architectures for the **[Architecting With Shrey](https://www.youtube.com/@ArchitectingWithShrey)** YouTube channel.

## Episodes

| Episode | Topic | Core Stack | Folder |
| :--- | :--- | :--- | :--- |
| **EP 01** | I Built an AI Research Agent in 60 Seconds — Now Let's Fix Its 5 Fatal Flaws | Python, OpenAI SDK, Pydantic | [`./ep01-production-research-agent`](./ep01-production-research-agent) |

## How to Use This Repository

Each episode folder contains two versions so you can follow along step by step:
1. `01_ai_prototype_broken/` — The fragile starter code demonstrating real-world failure modes.
2. `02_production_refactored/` — The modular, production-ready architecture built during the video.

### Quick Start
```bash
git clone https://github.com/architecting-with-shrey/youtube-episodes.git
cd youtube-episodes/ep01-production-research-agent
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
```

## Connect
- **YouTube:** [@ArchitectingWithShrey](https://www.youtube.com/@ArchitectingWithShrey)
- **GitHub:** [architecting-with-shrey](https://github.com/architecting-with-shrey)
