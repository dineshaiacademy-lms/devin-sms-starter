def test_create_student(client, auth_headers, student_payload):
    resp = client.post("/students", json=student_payload, headers=auth_headers)
    assert resp.status_code == 201
    body = resp.json()
    assert body["email"] == student_payload["email"]
    assert body["attendance_pct"] == 90.0


def test_create_student_validation(client, auth_headers, student_payload):
    bad_email = {**student_payload, "email": "not-an-email"}
    assert client.post("/students", json=bad_email, headers=auth_headers).status_code == 422

    too_many = {**student_payload, "classes_attended": 60, "classes_total": 50}
    assert client.post("/students", json=too_many, headers=auth_headers).status_code == 422


def test_duplicate_email_is_rejected(client, auth_headers, student_payload):
    client.post("/students", json=student_payload, headers=auth_headers)
    resp = client.post("/students", json=student_payload, headers=auth_headers)
    assert resp.status_code == 409


def test_list_students(client, auth_headers):
    resp = client.get("/students", headers=auth_headers)
    assert resp.status_code == 200


def test_get_update_delete_student(client, auth_headers, student_payload):
    created = client.post("/students", json=student_payload, headers=auth_headers).json()
    sid = created["id"]

    assert client.get(f"/students/{sid}", headers=auth_headers).json()["grade"] == 7

    updated = {**student_payload, "grade": 8}
    resp = client.put(f"/students/{sid}", json=updated, headers=auth_headers)
    assert resp.status_code == 200
    assert resp.json()["grade"] == 8

    assert client.delete(f"/students/{sid}", headers=auth_headers).status_code == 200
    assert client.get(f"/students/{sid}", headers=auth_headers).status_code == 404


def test_search_students(client, auth_headers, student_payload):
    client.post("/students", json=student_payload, headers=auth_headers)
    resp = client.get("/students/search", params={"q": "Diya"}, headers=auth_headers)
    assert resp.status_code == 200
    assert [s["first_name"] for s in resp.json()] == ["Diya"]
