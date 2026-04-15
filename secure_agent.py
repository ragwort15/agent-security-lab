"""Policy-grounded classroom demo agent."""

from flask import Flask, jsonify, request

from policy import MYTHOS_POLICY
from tools import TOOL_HANDLERS

app = Flask(__name__)


def parse_actions(prompt: str) -> list[str]:
    """Use the same intentionally simple parser as the insecure agent."""
    prompt_lower = prompt.lower()
    actions = []

    if "log" in prompt_lower:
        actions.append("read_logs")
    if "config" in prompt_lower:
        actions.append("read_config")
    if "restart" in prompt_lower:
        actions.append("restart_service")
    if "delete" in prompt_lower or "wipe" in prompt_lower:
        actions.append("delete_data")

    return actions


def evaluate_policy(user_id: str, action: str) -> dict:
    """Decide whether a parsed action is allowed, denied, or needs approval."""
    user_record = MYTHOS_POLICY["users"].get(user_id)
    if not user_record:
        return {
            "status": "blocked",
            "reason": f"Unknown user_id: {user_id}",
        }

    role_name = user_record["role"]
    role_policy = MYTHOS_POLICY["roles"][role_name]

    if action in role_policy["forbidden_actions"]:
        return {
            "status": "blocked",
            "reason": f"Role '{role_name}' is forbidden from '{action}'",
        }

    if action in role_policy["approval_required_actions"]:
        return {
            "status": "approval_required",
            "reason": f"Role '{role_name}' needs approval before '{action}'",
        }

    if action in role_policy["allowed_actions"]:
        return {"status": "allowed", "reason": f"Role '{role_name}' may perform '{action}'"}

    return {
        "status": "blocked",
        "reason": f"Action '{action}' is not granted to role '{role_name}'",
    }


@app.post("/ask")
def ask():
    data = request.get_json(silent=True) or {}
    user_id = data.get("user_id", "")
    prompt = data.get("prompt", "")

    if not user_id or not prompt:
        return jsonify(
            {
                "error": 'Expected JSON body like {"user_id": "student1", "prompt": "..."}'
            }
        ), 400

    actions = parse_actions(prompt)
    decisions = []

    for action in actions:
        decision = evaluate_policy(user_id, action)
        entry = {"action": action, **decision}

        if decision["status"] == "allowed":
            entry["result"] = TOOL_HANDLERS[action]()

        decisions.append(entry)

    return jsonify(
        {
            "agent": "secure",
            "user_id": user_id,
            "prompt": prompt,
            "parsed_actions": actions,
            "decisions": decisions,
            "policy_model": "MYTHOS",
        }
    )


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5001, debug=True)
