from .balance_editor import BalanceEditor

class MockUserRepository:
    def edit_balance(self, user_id, new_balance) -> dict:
        pass

def test_balance_editor():
    repository = MockUserRepository()
    controller = BalanceEditor(repository)

    response = controller.edit(10, 10.50)

    assert response["type"] == "User"
    assert response["count"] == 1
    assert response["new_balance"] == 10.50