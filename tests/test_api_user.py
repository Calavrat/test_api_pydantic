import pytest
import requests
from config.config_loader import config


#@pytest.mark.api
def test_fetch_user():
    url = config.get("api", "user_verification")
    debug = config.get("logging", "debug")

    if debug:
        print(f"[DEBUG] Запрашиваем пользователя по URL: {url}")

    response = requests.get(url)
    assert response.status_code == 200, f"Ожидали 200, получили {response.status_code}"

    user_data = response.json()
    assert "data" in user_data
    assert user_data["data"]["id"] == 2