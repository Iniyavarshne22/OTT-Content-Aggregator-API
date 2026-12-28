
def test_home_api(client):
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {
        "message": "OTT Content Aggregator API is running"
    }

def test_openapi_schema(client):
    response = client.get("/openapi.json")

    assert response.status_code == 200

    schema = response.json()

    assert schema["info"]["title"] == "OTT Content Aggregator API"
    assert "/auth/register" in schema["paths"]
    assert "/auth/login" in schema["paths"]


def test_swagger_documentation(client):
    response = client.get("/docs")

    assert response.status_code == 200
    assert "text/html" in response.headers["content-type"]