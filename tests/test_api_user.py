import json
from http.client import responses

import pytest
import requests
from config.config_loader import config
from models.pet import Pet
import logging
from pydantic import ValidationError
from data.pet import NEW_PET

#@pytest.mark.api
@pytest.mark.flaky(reruns=3)
def test_fetch_pet():
    url = config.get("api", "pet")
    # Create Pet
    response_create = requests.post(url, json=NEW_PET)
    assert response_create.status_code in [200, 201], logging.error("Не удалось создать питомца")
    created_pet = response_create.json()
    pet_id = created_pet["id"]
    logging.info(f"Создан питомец с ID: {pet_id}")

    # Get Pet
    response_get = requests.get(f'{url}/{pet_id}')
    assert response_get.status_code == 200, logging.error(f'Ожидали 200, получили {response_get.status_code}')
    response_json = response_get.json()
    assert 'tags' in response_json, logging.error(f'В ответе отсутвует поле tags')

    try:
        pet_response = Pet(**response_json)
    except ValidationError as e:
        pytest.fail(f'Ошибка валидации Pydantic: {e}')
    assert len(pet_response.name) <=10, logging.error(f'Кличка питомца больше 10 символов')

    # Delete Pet
    response_delete = requests.delete(f'{url}/{pet_id}')
    assert   response_delete.status_code == 200, logging.error(f'Ожидали 200, получили {response_delete.status_code}')
