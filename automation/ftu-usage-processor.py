import json
from datetime import datetime, timezone


def process_ftu_event(event_payload: dict) -> dict:
    tenant_id = event_payload.get("tenant_id", "unknown")
    prompt_tokens = int(event_payload.get("prompt_tokens", 0))
    completion_tokens = int(event_payload.get("completion_tokens", 0))
    total_tokens = prompt_tokens + completion_tokens
    return {
        "tenant_id": tenant_id,
        "total_tokens": total_tokens,
        "timestamp": datetime.now(timezone.utc).isoformat(),
        "ftu_status": "compliant" if total_tokens <= 100000 else "throttled",
    }


if __name__ == "__main__":
    sample = {"tenant_id": "ai-apps-prod", "prompt_tokens": 1200, "completion_tokens": 450}
    print(json.dumps(process_ftu_event(sample), indent=2))