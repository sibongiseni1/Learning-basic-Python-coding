import string, random
char = string.ascii_letters + string.digits + string.punctuation
password = ''.join(random.sample(char,12))
print("Generated Password: ", password) 