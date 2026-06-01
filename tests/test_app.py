from app import app


def test_home_page_renders_welcome_message():
    client = app.test_client()

    response = client.get("/")

    assert response.status_code == 200
    assert b"Flask Starter Template" in response.data
