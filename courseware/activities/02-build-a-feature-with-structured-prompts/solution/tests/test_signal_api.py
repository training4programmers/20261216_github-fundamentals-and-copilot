from fastapi.testclient import TestClient


def test_a_case_overruled_by_a_higher_court_is_negative(client: TestClient) -> None:
    signal = client.get("/cases/CASE-1013/signal").json()

    assert signal["signal"] == "negative"
    assert signal["case_ids"] == ["CASE-1003"]


def test_a_case_that_was_criticized_is_caution(client: TestClient) -> None:
    signal = client.get("/cases/CASE-1007/signal").json()

    assert signal["signal"] == "caution"
    assert signal["case_ids"] == ["CASE-1018"]


def test_a_case_that_was_followed_is_positive(client: TestClient) -> None:
    signal = client.get("/cases/CASE-1009/signal").json()

    assert signal["signal"] == "positive"
    assert signal["case_ids"] == ["CASE-1010"]


def test_a_case_nothing_cites_is_neutral(client: TestClient) -> None:
    signal = client.get("/cases/CASE-1021/signal").json()

    assert signal["signal"] == "neutral"
    assert signal["case_ids"] == []


def test_the_signal_of_an_unknown_case_is_a_404(client: TestClient) -> None:
    assert client.get("/cases/CASE-0000/signal").status_code == 404
