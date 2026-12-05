import os
import pytest
import requests

@pytest.fixture
def base_url():
    return os.getenv("RESTFUL_BOOKER_URL", "https://restful-booker.herokuapp.com").rstrip("/")

@pytest.fixture
def session():
    s = requests.Session()
    s.headers.update({"Accept": "application/json", "Content-Type": "application/json"})
    yield s
    s.close()
