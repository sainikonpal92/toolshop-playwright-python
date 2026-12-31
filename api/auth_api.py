from playwright.sync_api import APIRequestContext

BASE_API = "https://api.practicesoftwaretesting.com"


def register_user(request: APIRequestContext, email: str, password: str):
    payload = {
        "first_name": "Test",
        "last_name": "User",
        "address": {
            "street": "Main Street",
            "house_number": "123",
            "city": "Austin",
            "state": "Texas",
            "country": "US",
            "postal_code": "73301",
        },
        "phone": "5551234567",
        "dob": "1995-05-15",
        "email": email,
        "password": password,
    }
    response = request.post(f"{BASE_API}/users/register", data=payload)
    assert response.status == 201, f"Registration failed: {response.text()}"
    return response.json()