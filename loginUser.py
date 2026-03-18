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
                self.logged_in = True
                return True
        return False
    
    def logout(self):
        self.current_user = None
        self.logged_in = False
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
        if self.email_exists(email_id):
            return False
        
        hashed_password = self.hash_password(password)
        new_user = {'email_id': email_id, 'password': hashed_password, 'role': role}
        self.users.append(new_user)
        self.csv_manager.write_csv(self.users, fieldnames=FIELDNAMES)
        return True
    
    def delete_user(self, email_id):
        original_count = len(self.users)
        self.users = [user for user in self.users if user['email_id'] != email_id]
        if len(self.users) < original_count:
            self.csv_manager.write_csv(self.users, fieldnames=FIELDNAMES)
            return True
        return False
    
    def email_exists(self, email_id):
        for user in self.users:
            if user['email_id'] == email_id:
                return True
        return False

    def hash_password(self, password):
        return hashlib.sha256(password.encode()).hexdigest()