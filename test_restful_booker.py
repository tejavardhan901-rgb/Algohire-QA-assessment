import os
import time
import pytest

@pytest.fixture
def credentials():
    # Use only practice credentials. Override through environment variables if needed.
    return {
        "username": os.getenv("RB_USERNAME", "admin"),
        "password": os.getenv("RB_PASSWORD", "password123"),
    }

def test_health_endpoint(base_url, session):
    r = session.get(f"{base_url}/ping", timeout=15)
    assert r.status_code in (200, 201)

def test_get_booking_list(base_url, session):
    r = session.get(f"{base_url}/booking", timeout=15)
    assert r.status_code == 200
    assert isinstance(r.json(), list)

def test_get_booking_filter_accepts_query(base_url, session):
    r = session.get(f"{base_url}/booking?firstname=Jim&lastname=Brown", timeout=15)
    assert r.status_code == 200
    assert isinstance(r.json(), list)

def test_get_nonexistent_booking(base_url, session):
    r = session.get(f"{base_url}/booking/99999999", timeout=15)
    assert r.status_code == 404

def test_auth_valid_credentials(base_url, session, credentials):
    r = session.post(f"{base_url}/auth", json=credentials, timeout=15)
    assert r.status_code == 200
    assert isinstance(r.json().get("token"), str)

def test_auth_invalid_credentials(base_url, session):
    r = session.post(f"{base_url}/auth", json={"username":"wrong","password":"wrong"}, timeout=15)
    assert r.status_code == 200
    assert "reason" in r.json()

def test_create_booking_and_read_update_partial_delete_chain(base_url, session, credentials):
    # Six dependent operations: token, create, read, full update, partial update, delete + confirm.
    start = time.perf_counter()
    auth = session.post(f"{base_url}/auth", json=credentials, timeout=15)
    assert auth.status_code == 200, auth.text
    token = auth.json()["token"]
    assert token

    payload = {
        "firstname": "QA", "lastname": "Assessment",
        "totalprice": 123, "depositpaid": False,
        "bookingdates": {"checkin": "2027-01-10", "checkout": "2027-01-12"},
        "additionalneeds": "Breakfast"
    }
    created = session.post(f"{base_url}/booking", json=payload, timeout=15)
    assert created.status_code == 200, created.text
    booking_id = created.json()["bookingid"]
    assert booking_id

    read = session.get(f"{base_url}/booking/{booking_id}", timeout=15)
    assert read.status_code == 200
    assert read.json()["firstname"] == "QA"

    updated_payload = {**payload, "firstname": "QAUpdated"}
    headers = {"Cookie": f"token={token}"}
    updated = session.put(f"{base_url}/booking/{booking_id}", json=updated_payload, headers=headers, timeout=15)
    assert updated.status_code == 200, updated.text
    assert updated.json()["firstname"] == "QAUpdated"

    patched = session.patch(f"{base_url}/booking/{booking_id}", json={"additionalneeds":"Late checkout"}, headers=headers, timeout=15)
    assert patched.status_code == 200, patched.text
    assert patched.json()["additionalneeds"] == "Late checkout"

    deleted = session.delete(f"{base_url}/booking/{booking_id}", headers=headers, timeout=15)
    assert deleted.status_code in (200, 201)
    gone = session.get(f"{base_url}/booking/{booking_id}", timeout=15)
    assert gone.status_code == 404

    elapsed = time.perf_counter() - start
    assert elapsed < 60
    assert "application/json" in created.headers.get("Content-Type", "").lower()

def test_create_booking_invalid_payload(base_url, session):
    r = session.post(f"{base_url}/booking", json={"firstname":"Only"}, timeout=15)
    assert r.status_code in (400, 500), f"Unexpected response: {r.status_code} {r.text}"

def test_update_without_auth_is_rejected(base_url, session):
    # Create a disposable record for the permission check.
    payload = {
        "firstname":"QA", "lastname":"NoAuth", "totalprice":50, "depositpaid":False,
        "bookingdates":{"checkin":"2027-02-10","checkout":"2027-02-11"},
        "additionalneeds":"None"
    }
    created = session.post(f"{base_url}/booking", json=payload, timeout=15)
    assert created.status_code == 200, created.text
    bid = created.json()["bookingid"]
    r = session.put(f"{base_url}/booking/{bid}", json=payload, timeout=15)
    assert r.status_code in (401, 403)
    # Cleanup with token to avoid leaving test data behind.
    token_resp = session.post(f"{base_url}/auth", json={"username":"admin","password":"password123"}, timeout=15)
    if token_resp.status_code == 200 and token_resp.json().get("token"):
        session.delete(f"{base_url}/booking/{bid}", headers={"Cookie":f"token={token_resp.json()['token']}"}, timeout=15)

def test_create_booking_response_has_id(base_url, session):
    payload = {
        "firstname":"QA", "lastname":"CreateCheck", "totalprice":60, "depositpaid":False,
        "bookingdates":{"checkin":"2027-03-10","checkout":"2027-03-11"},
        "additionalneeds":"None"
    }
    r = session.post(f"{base_url}/booking", json=payload, timeout=15)
    assert r.status_code == 200
    assert isinstance(r.json().get("bookingid"), int)

def test_get_booking_response_content_type(base_url, session):
    r = session.get(f"{base_url}/booking", timeout=15)
    assert "application/json" in r.headers.get("Content-Type", "").lower()

def test_auth_missing_fields(base_url, session):
    r = session.post(f"{base_url}/auth", json={}, timeout=15)
    assert r.status_code in (200, 400)
    assert "token" not in r.json()

def test_booking_search_with_unknown_name(base_url, session):
    r = session.get(f"{base_url}/booking?firstname=NoSuchQAUser987", timeout=15)
    assert r.status_code == 200
    assert r.json() == []

def test_booking_create_records_response_time(base_url, session):
    payload = {
        "firstname":"QA", "lastname":"Timing", "totalprice":70, "depositpaid":False,
        "bookingdates":{"checkin":"2027-04-10","checkout":"2027-04-11"},
        "additionalneeds":"None"
    }
    r = session.post(f"{base_url}/booking", json=payload, timeout=15)
    assert r.status_code == 200
    assert r.elapsed.total_seconds() < 10
