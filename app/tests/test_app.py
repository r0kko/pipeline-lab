from app import app


def client():
    app.config["TESTING"] = True
    return app.test_client()


def test_index_returns_200():
    response = client().get("/")
    assert response.status_code == 200


def test_index_contains_version():
    payload = client().get("/").get_json()
    assert payload["service"] == "demo-app"
    assert "version" in payload


def test_index_links_to_health():
    api = client()
    url = api.get("/").get_json()["health_url"]
    assert url == "/health"
    assert api.get(url).get_json() == {"status": "ok"}


def test_health_is_ok():
    payload = client().get("/health").get_json()
    assert payload == {"status": "ok"}
