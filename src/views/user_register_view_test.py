import pytest
from src.views.http_types.http_request import HttpRequest
from src.views.http_types.http_response import HttpResponse
from .user_register_view import UserRegisterView

class MockController:
    def register_user(self, username, password):
        return { "alguma": "coisa" }

def test_handle_user_register():

    body = {
        "username": "MyUsername",
        "password": "MyPassword"
    }

    request = HttpRequest(body=body)

    mockController = MockController()
    user_register_view = UserRegisterView(mockController)

    response = user_register_view.handle(request)

    assert isinstance(response, HttpResponse)
    assert response.body == {'data': {'alguma': 'coisa'}}
    assert response.status_code == 201


def test_handle_user_register_with_validation_error():

    body = {
        "password": "MyPassword"
    }

    request = HttpRequest(body=body)

    mockController = MockController()
    user_register_view = UserRegisterView(mockController)

    with pytest.raises(Exception):
        user_register_view.handle(request)

