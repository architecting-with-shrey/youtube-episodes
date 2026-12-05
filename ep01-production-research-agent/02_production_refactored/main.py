from orchestrator import run_safe_agent
from tools import web_search_mock

if __name__ == "__main__":
    print("--- Running Happy Path ---")
    print(run_safe_agent("AI coding trends", web_search_mock))

    print("\n--- Running Prompt Injection Edge Case ---")
    print(run_safe_agent("edge_case injection test", web_search_mock))
