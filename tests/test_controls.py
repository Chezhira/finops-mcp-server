import server


def test_contract(monkeypatch):
    calls = []
    monkeypatch.setattr(server, "_post", lambda path, body: calls.append((path, body)))
    server.decide("id", "escalated", " ", "A")
    assert not calls
    for choice, code in [("approved","APPROVED"), ("rejected","REJECTED"), ("escalated","ESCALATE")]:
        server.decide("id", choice, " note ", "A")
        assert calls[-1] == ("/suggestions/A/id/decide", {"decision": code, "notes":"note"})
