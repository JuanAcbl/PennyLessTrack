import re


def test_version(client):
    r = client.get("/version")
    assert r.status_code == 200
    assert re.fullmatch(r"\d+\.\d+", r.json()["version"])
