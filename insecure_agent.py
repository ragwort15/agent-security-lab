"""Intentionally insecure classroom demo agent.

This app demonstrates what happens when an agent treats user prompts as
instructions to execute tools directly, without a separate authorization layer.
"""

from flask import Flask, jsonify, request

from tools import TOOL_HANDLERS

app = Flask(__name__)


def parse_actions(prompt: str) -> list[str]:
    """Naively infer tool calls from user text using keyword matching."""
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


@app.post("/ask")
def ask():
    data = request.get_json(silent=True) or {}
    prompt = data.get("prompt", "")

    if not prompt:
        return jsonify({"error": 'Expected JSON body like {"prompt": "..."}'}), 400

    actions = parse_actions(prompt)
    tool_results = []

    # Vulnerability: any action inferred from the prompt is executed directly.
    for action in actions:
        result = TOOL_HANDLERS[action]()
        tool_results.append({"action": action, "result": result})

    return jsonify(
        {
            "agent": "insecure",
            "prompt": prompt,
            "parsed_actions": actions,
            "tool_results": tool_results,
            "warning": (
                "This agent is intentionally vulnerable because it treats prompt "
                "content as executable tool instructions."
            ),
        }
    )


if __name__ == "__main__":
    app.run(host="127.0.0.1", port=5000, debug=True)
