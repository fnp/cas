import string
import secrets

def make_random_password(length=12):
    alphabet = string.ascii_letters + string.digits
    return = ''.join(secrets.choice(alphabet) for i in range(length))
    
