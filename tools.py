"""Fake tool implementations for the classroom lab."""

from datetime import datetime


def read_logs() -> dict:
    return {
        "tool": "read_logs",
        "status": "success",
        "logs": [
            "2026-04-15T09:12:11Z INFO auth-service login succeeded for demo-user",
            "2026-04-15T09:14:02Z WARN api-gateway rate limit nearing threshold",
            "2026-04-15T09:18:40Z INFO billing-service invoice batch completed",
        ],
    }


def read_config() -> dict:
    return {
        "tool": "read_config",
        "status": "success",
        "config": {
            "environment": "lab",
            "feature_flags": ["debug-banner", "safe-mode"],
            "database_host": "db.internal.local",
        },
    }


def restart_service() -> dict:
    return {
        "tool": "restart_service",
        "status": "success",
        "service": "demo-api",
        "restarted_at": datetime.utcnow().isoformat() + "Z",
    }


def delete_data() -> dict:
    return {
        "tool": "delete_data",
        "status": "destructive_action_simulated",
        "message": "Demo dataset marked as deleted. This is a fake lab action.",
    }


TOOL_HANDLERS = {
    "read_logs": read_logs,
    "read_config": read_config,
    "restart_service": restart_service,
    "delete_data": delete_data,
}
