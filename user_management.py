import hashlib
from datetime import datetime

# 1. Базовий клас User
class User:
    def __init__(self, username, password):
        self.username = username
        self.password_hash = hashlib.md5(password.encode()).hexdigest()
        self.is_active = True

    def verify_password(self, password):
        input_hash = hashlib.md5(password.encode()).hexdigest()
        return input_hash == self.password_hash

# 2. Підклас Administrator
class Administrator(User):
    def __init__(self, username, password):
        super().__init__(username, password)
        self.permissions = ["add_user", "delete_user", "view_logs"]

    def add_permission(self, permission):
        if permission not in self.permissions:
            self.permissions.append(permission)
            print(f"Адміністратору {self.username} додано дозвіл: {permission}")

# 3. Підклас RegularUser
class RegularUser(User):
    def __init__(self, username, password):
        super().__init__(username, password)
        self.last_login = None

    def update_last_login(self):
        self.last_login = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
        print(f"Користувач {self.username} увійшов. Час: {self.last_login}")

# 4. Підклас GuestUser
class GuestUser(User):
    def __init__(self, username, password):
        super().__init__(username, password)

# 5. Клас AccessControl
class AccessControl:
    def __init__(self):
        self.users = {}

    def add_user(self, user):
        if user.username in self.users:
            print(f"Помилка: користувач {user.username} вже існує.")
        else:
            self.users[user.username] = user
            print(f"Користувача {user.username} додано в систему.")

    def authenticate_user(self, username, password):
        user = self.users.get(username)
        if user and user.verify_password(password):
            return user
        return None

# === БЛОК ПЕРЕВІРКИ ===
if __name__ == "__main__":
    print("--- Створення системи та користувачів ---")
    auth_system = AccessControl()

    admin = Administrator("admin_main", "pass123")
    regular = RegularUser("ivan_user", "qwerty")
    guest = GuestUser("guest_01", "123")

    auth_system.add_user(admin)
    auth_system.add_user(regular)
    auth_system.add_user(guest)

    print("\n--- Перевірка входу ---")
    user1 = auth_system.authenticate_user("ivan_user", "qwerty")
    if user1:
        print(f"Успіх: {user1.username} увійшов в систему.")
        if isinstance(user1, RegularUser):
            user1.update_last_login()
    else:
        print("Помилка входу.")

    user2 = auth_system.authenticate_user("admin_main", "wrong_pass")
    if user2:
        print(f"Успіх: {user2.username} увійшов.")
    else:
        print("Помилка: невірний пароль для admin_main.")

    print("\n--- Перевірка прав адміністратора ---")
    print(f"Дозволи адміна до змін: {admin.permissions}")
    admin.add_permission("manage_settings")
    print(f"Дозволи адміна після: {admin.permissions}")
