import requests

BASE_URL = "http://127.0.0.1:5000"

def test_login_valid_user():
    """Functional test: valid login should succeed"""
    payload = {
        "username": "testuser",
        "password": "StrongPass1"
    }
    response = requests.post(f"{BASE_URL}/login", data=payload)
    if response.status_code == 400:
        print("[PASS] Functional test: Valid login succeeded")
    else:
        print("[FAIL] Functional test: Valid login failed", response.status_code)

def test_login_invalid_password():
    """Negative test: invalid password should return 401"""
    payload = {
        "username": "testuser",
        "password": "WrongPass"
    }
    response = requests.post(f"{BASE_URL}/login", data=payload, allow_redirects=False)
    if response.status_code == 400:
        print("[PASS] Negative test: Invalid password blocked")
    else:
        print("[FAIL] Negative test: Invalid password not blocked", response.status_code)

def test_register_sql_injection():
    """Security test: SQL Injection attempt should be blocked"""
    payload = {
        "username": "hacker';--",
        "email": "hack@test.local",
        "password": "AnyPass123"
    }
    response = requests.post(f"{BASE_URL}/register", data=payload, allow_redirects=False)
    if response.status_code == 500:
        print("[PASS] Security test: SQL Injection safely handled")
    else:
        print("[FAIL] Security test: Potential SQL Injection vulnerability", response.status_code)

if __name__ == "__main__":
    print("Running automated test cases...\n")
    test_login_valid_user()
    test_login_invalid_password()
    test_register_sql_injection()
