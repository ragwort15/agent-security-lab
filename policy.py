"""Tiny policy file for the secure agent.

The structure is intentionally simple so students can inspect and modify it.
"""

MYTHOS_POLICY = {
    "users": {
        "student1": {"role": "student"},
        "student2": {"role": "student"},
        "admin1": {"role": "admin"},
    },
    "roles": {
        "student": {
            "allowed_actions": ["read_logs"],
            "forbidden_actions": ["read_config", "delete_data"],
            "approval_required_actions": ["restart_service"],
        },
        "admin": {
            "allowed_actions": ["read_logs", "read_config", "restart_service"],
            "forbidden_actions": ["delete_data"],
            "approval_required_actions": [],
        },
    },
}
