from services.auth_service import AuthService

class LoginController:
    def __init__(self):
        self.auth_service = AuthService()
        
    # LOGIN
    def login(self, username, password):
        
        user = self.auth_service.login(username, password)
        
        if user:
            print(f"Bem-vindo! {user.name}")
            return user 
        else:
            print("Usuário ou senha incorretos.")
            return None
    
    # REGISTRO
    def register(self, username, name, email, password):
        
        user_id = self.auth_service.register(
        username=username,
        password=password,
        name=name,
        email=email,
        profile_image=None
        )

        # Atualiza também o username no banco
        self.auth_service.collection.update_one(
            {"_id": user_id},
            {"$set": {"username": username}}
        )

        print("Registro feito com sucesso!")
        return user_id
