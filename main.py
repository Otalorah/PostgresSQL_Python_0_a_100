from database import get_db, create_tables

from schemas import UserSchema

create_tables()
db = next(get_db())


# print("================================================================="  )
# users = db.query(UserSchema).all()
# print(users)

# user = UserSchema(username="juan manuel", password="1234")

# db.add(user)
# db.commit()
# db.refresh(user)


# Update an existing user
# Fetch the user to update
# username = input("Enter the username to update: ")
user_to_update = db.query(UserSchema).all()
users = [user.model_dump() for user in user_to_update]

for user in users:
      print("Nombre de usuario:", user["username"], "Contraseña:", user["password"])


# if user_to_update:
#     # Update the user's attributes
#     user_to_update.password = "56787"
    
#     # Commit the changes to the database
#     db.commit()
#     db.refresh(user_to_update)
# else:
#     print("User not found.")



# Delete the user
# db_user = db.query(UserSchema).filter(UserSchema.username == "juan manuel").first()
# if db_user:
#     db.delete(db_user)
#     db.commit()
#     db.refresh(db_user)






# Add a new user from a dictionary
# new_user_data = {"username": "juan", "password": "secure_password"}
# new_user = UserSchema(**new_user_data)

# db.add(new_user)
# db.commit()
# db.refresh(new_user)
# print("New user added successfully:", new_user.model_dump())