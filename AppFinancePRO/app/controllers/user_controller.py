from services.user_service import UserService

class UserController:
    def __init__(self):
        self.service = UserService()

    def update_user(self, user_id, data):
        return self.service.update_user(user_id, data)

    def get_user(self, user_id):
        return self.service.get_user(user_id)
