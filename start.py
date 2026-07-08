from app.database.users_db import get_users

users = get_users()

for user in users:
    print(user)