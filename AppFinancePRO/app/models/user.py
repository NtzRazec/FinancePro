


class User:
    def __init__(self, user_id, name, email, password_hash, profile_image=None, username=None):
        self.user_id = user_id
        self.name = name
        self.email= email
        self.password_hash = password_hash
        self.profile_image = profile_image
        self.username = username
        