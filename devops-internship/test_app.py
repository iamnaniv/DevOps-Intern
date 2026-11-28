import app as app_module


def client():
    app_module.app.config["TESTING"] = True
    return app_module.app.test_client()


def test_health_ok():
    resp = client().get("/health")
    assert resp.status_code == 200
    assert resp.get_json() == {"status": "ok"}


def test_index_lists_endpoints():
    resp = client().get("/")
    assert resp.status_code == 200
    assert "/health" in resp.get_json()["endpoints"]


def test_visits_increments_in_memory(monkeypatch):
    monkeypatch.setattr(app_module, "DATABASE_URL", None)
    monkeypatch.setattr(app_module, "_memory_counter", 0)
    c = client()
    first = c.get("/visits").get_json()
    second = c.get("/visits").get_json()
    assert first == {"visits": 1, "backend": "memory"}
    assert second["visits"] == 2


def test_visits_returns_503_when_db_fails(monkeypatch):
    monkeypatch.setattr(app_module, "DATABASE_URL", "postgresql://bad:bad@nowhere:5432/x")

    def boom():
        raise RuntimeError("db down")

    monkeypatch.setattr(app_module, "_db_increment", boom)
    resp = client().get("/visits")
    assert resp.status_code == 503
