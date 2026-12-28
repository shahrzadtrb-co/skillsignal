import httpx
import pytest

from skillsignal.fetch import fetch_page

def test_fetch_page_raises_on_server_error(monkeypatch):
    # prepare: a fake httpx.get that always answers with status 500
    def fake_get(url, params, timeout):
        return httpx.Response(500, request=httpx.Request("GET", url))

    # monkeypatch the httpx.get function to use the fake_get
    monkeypatch.setattr(httpx, "get", fake_get)

    # run and check
    with pytest.raises(httpx.HTTPStatusError):
        fetch_page(1)


def test_fetch_page_returns_data(monkeypatch):
    # prepare: a fake httpx.get that always answers with status 200 and an empty job list
    def fake_get(url, params, timeout):
        return httpx.Response(200, json={"data": []}, request=httpx.Request("GET", url))

    # replace the real httpx.get with the fake one, only for this test
    monkeypatch.setattr(httpx, "get", fake_get)

    # run: fetch_page calls the fake, so no internet is needed
    result = fetch_page(1)

    # check: fetch_page returns the same dict that the fake sent
    assert result == {"data": ["wrong"]}