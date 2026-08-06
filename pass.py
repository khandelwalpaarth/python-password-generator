import random

print("==============================================")
print("         Password Generator by Parth          ")
print("==============================================")

pass_len = int(input("Enter the Password Length Needed: "))
if pass_len < 6:
    print("Password Length should be at least 6 characters long.")
    exit()

letters = "abcdefghijklmnopqrstuvwxyzABCDEFGHIJKLMNOPQRSTUVWXYZ"
numbers = "0123456789"
symbols = "!@#$%^&*?/"

all_chars = letters + numbers + symbols
tuff_pass = ""

for i in range(pass_len):
    rand_pass = random.choice(all_chars)
    tuff_pass += rand_pass

print("\nYour Tuff Password: ", tuff_pass)



