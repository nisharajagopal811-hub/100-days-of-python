import secrets
import string

length=int(input("password length:"))
chars+string.ascii_letters+string.digits+string.punctuation
print("password:","".join(secrets.choice(chars) for_for_in range(length)))
