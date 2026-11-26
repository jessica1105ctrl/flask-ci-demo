from app import app, add

def test_add():
    assert add(2, 3) == 6

def test_home():
    client = app.test_client()
    res = client.get("/")
    assert res.status_code == 200
    assert res.get_json()["message"] == "Hello from CI/CD"

def test_health():
    client = app.test_client()
    assert client.get("/health").get_json()["status"] == "ok"
