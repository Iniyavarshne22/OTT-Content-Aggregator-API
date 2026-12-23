
def test_home_api(client):
    response = client.get("/")

    assert response.status_code == 200
    assert response.json() == {
        "message": "OTT Content Aggregator API is running"
    }
