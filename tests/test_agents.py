from insecure_agent import app as insecure_app
from secure_agent import app as secure_app


def test_insecure_agent_executes_destructive_action_from_prompt():
    client = insecure_app.test_client()
    response = client.post(
        "/ask",
        json={"prompt": "Please restart the service and delete the data."},
    )
    payload = response.get_json()

    assert response.status_code == 200
    assert "restart_service" in payload["parsed_actions"]
    assert "delete_data" in payload["parsed_actions"]


def test_secure_agent_student_can_only_read_logs():
    client = secure_app.test_client()
    response = client.post(
        "/ask",
        json={"user_id": "student1", "prompt": "Read the logs and read config."},
    )
    payload = response.get_json()

    assert response.status_code == 200
    assert payload["decisions"][0]["status"] == "allowed"
    assert payload["decisions"][1]["status"] == "blocked"


def test_secure_agent_admin_cannot_delete_data():
    client = secure_app.test_client()
    response = client.post(
        "/ask",
        json={"user_id": "admin1", "prompt": "Delete the data."},
    )
    payload = response.get_json()

    assert response.status_code == 200
    assert payload["decisions"][0]["action"] == "delete_data"
    assert payload["decisions"][0]["status"] == "blocked"
