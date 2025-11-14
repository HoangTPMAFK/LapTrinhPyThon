import random
def generate_password():
    length = random.randint(7, 10)
    pw = "".join(chr(random.randint(33, 126)) for _ in range(length))
    return pw
print("Mật khẩu ngẫu nhiên:", generate_password())