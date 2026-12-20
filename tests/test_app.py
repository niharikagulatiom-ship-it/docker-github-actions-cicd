from app import app, tasks

def test_home():
    client = app.test_client()
    response = client.get("/")
    assert response.status_code == 200

def test_health():
    client = app.test_client()
    response = client.get("/health")
    assert response.status_code == 200
    assert response.get_json() == {"status": "healthy"}

def test_add_task():
    tasks.clear()
    client = app.test_client()
    response = client.post(
        "/add",
        data={"task": "Learn DevOps"},
        follow_redirects=True
    )
    assert response.status_code == 200
    assert b"Learn DevOps" in response.data

def test_delete_task():
    tasks.clear()
    tasks.append("Learn Docker")
    client = app.test_client()
    response = client.post("/delete/0", follow_redirects=True)
    assert response.status_code == 200
    assert len(tasks) == 0