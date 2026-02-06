import pytest
from src.controllers.person_creator_controller import PersonCreatorController

class MockPeopleRepository:
    def insert_person(self, first_name: str, last_name: str, age: int, pet_id: int):
        pass

def teste_create():
    person_infor={
        "first_name": "Fulano",
        "last_name": "deTall",
        "age": 30,
        "pet_id": 123
    }
    controller = PersonCreatorController(MockPeopleRepository())
    response = controller.create(person_infor)

    assert response ["data"] ["type"] == "Person"
    assert response ["data"] ["count"] == 1
    assert response ["data"] ["attributes"] == person_infor

def teste_create_error():
    person_infor={
        "first_name": "Fulano123",
        "last_name": "deTall",
        "age": 30,
        "pet_id": 123
    }
    controller = PersonCreatorController(MockPeopleRepository())
    with pytest.raises(Exception):
        controller.create(person_infor)
