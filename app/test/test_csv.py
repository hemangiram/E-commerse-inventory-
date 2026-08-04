from fastapi.testclient import TestClient

from app.main import app




client = TestClient(app)



def test_import_valid_csv():
    with open("app/data/sample_products.csv", "rb") as file:
        response = client.post(
            "/api/inventory/import-csv",
            files={
                "file": (
                    "sample_products.csv",
                    file,
                    "text/csv"
                )
            }
        )
    assert response.status_code == 200
    data = response.json()

    assert "imported" in data
    assert "failed" in data
    assert "errors" in data
    assert isinstance(data["imported"], int)
    assert isinstance(data["failed"], int)
    assert isinstance(data["errors"], list)





def test_import_invalid_file():
    with open("README.md", "rb") as file:
        response = client.post(
            "/api/inventory/import-csv",
            files={
                "file": (
                    "README.md",
                    file,
                    "text/plain"
                )
            }
        )
    assert response.status_code == 400



def test_import_empty_csv(tmp_path):
    empty_csv = tmp_path / "empty.csv"
    empty_csv.write_text("")
    with open(empty_csv, "rb") as file:
        response = client.post(
            "/api/inventory/import-csv",
            files={
                "file": (
                    "empty.csv",
                    file,
                    "text/csv"
                )
            }
        )
    assert response.status_code in (200, 400)