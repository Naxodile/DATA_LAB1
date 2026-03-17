"""
LoginUser overview: 
variables:
    Email_id
    password
Functions:
    Login()
    Logout()
    Change_password()
    Hash_password()
"""
import csvManager
import hashlib

FIELDNAMES = ['email_id', 'password', 'role']

class Users:
    logged_in = False

    def __init__(self):
        self.csv_manager = csvManager.csvManager('logins')
        self.users = self.csv_manager.read_csv()
        self.current_user = None

    def login(self, email_id, password):
        hashed_password = self.hash_password(password)
        for user in self.users:
            if user['email_id'] == email_id and user['password'] == hashed_password:
                self.current_user = user
                return True
        return False
    
    def logout(self):
        self.current_user = None
        return True
    
    def change_password(self, email_id, old_password, new_password):
        hashed_old_password = self.hash_password(old_password)
        hashed_new_password = self.hash_password(new_password)
        for user in self.users:
            if user['email_id'] == email_id and user['password'] == hashed_old_password:
                user['password'] = hashed_new_password
                self.csv_manager.write_csv(self.users, fieldnames=FIELDNAMES)
                return True
        return False
    
    def add_new_user(self, email_id, password, role):
        hashed_password = self.hash_password(password)
        new_user = {'email_id': email_id, 'password': hashed_password, 'role': role}
        self.users.append(new_user)
        self.csv_manager.write_csv(self.users, fieldnames=FIELDNAMES)
    
    def delete_user(self, email_id):
        self.users = [user for user in self.users if user['email_id'] != email_id]
        self.csv_manager.write_csv(self.users, fieldnames=FIELDNAMES)

    def hash_password(self, password):
        return hashlib.sha256(password.encode()).hexdigest()