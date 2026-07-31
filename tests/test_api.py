from fastapi.testclient import TestClient

from src.main import app

client = TestClient(app)


def test_create_and_list_expenses():
    response = client.post(
        "/expenses",
        json={
            "title": "Lunch",
            "amount": 12.5,
            "category": "Food",
            "date": "2026-07-31",
        },
    )
    assert response.status_code == 201
    payload = response.json()
    assert payload["title"] == "Lunch"
    assert payload["amount"] == 12.5

    list_response = client.get("/expenses")
    assert list_response.status_code == 200
    assert len(list_response.json()) >= 1


def test_filter_by_category_and_total():
    client.post(
        "/expenses",
        json={
            "title": "Taxi",
            "amount": 20,
            "category": "Transport",
            "date": "2026-07-31",
        },
    )
    client.post(
        "/expenses",
        json={
            "title": "Groceries",
            "amount": 35.75,
            "category": "Food",
            "date": "2026-07-31",
        },
    )

    filtered = client.get("/expenses/category/Food")
    assert filtered.status_code == 200
    categories = [item["category"] for item in filtered.json()]
    assert all(category.lower() == "food" for category in categories)

    total_response = client.get("/expenses/total")
    assert total_response.status_code == 200
    assert total_response.json()["total"] >= 68.25

    category_total = client.get("/expenses/total/Food")
    assert category_total.status_code == 200
    assert category_total.json()["category"] == "Food"


def test_delete_expense():
    response = client.post(
        "/expenses",
        json={
            "title": "Books",
            "amount": 15,
            "category": "Education",
            "date": "2026-07-31",
        },
    )
    expense_id = response.json()["id"]

    delete_response = client.delete(f"/expenses/{expense_id}")
    assert delete_response.status_code == 200
    assert delete_response.json()["message"] == "Expense deleted successfully"

    missing_response = client.delete(f"/expenses/{expense_id}")
    assert missing_response.status_code == 404
