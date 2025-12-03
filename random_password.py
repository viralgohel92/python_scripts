import random
import string

# Define the pool of characters
letters = string.ascii_lowercase  # a-z
uletters = string.ascii_uppercase  # A-Z
digits = string.digits            # 0-9
specials = "!@#$%^&*"

all_chars = letters + digits + specials + uletters

password = [
        random.choice(letters),
        random.choice(digits),
        random.choice(specials),
        random.choice(uletters)
    ]

random_pass = password + [random.choice(all_chars) for _ in range(0,4)]


random.shuffle(random_pass)

random_password = "".join(random_pass)
# Pick one random character

print(random_password)
