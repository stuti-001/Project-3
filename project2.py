###### PASSWORD GENERATOR#####

import random
import string

pass_len = 12
val = string.ascii_letters + string.digits + string.punctuation

password = "".join([random.choice(val)for i in range(pass_len)])

#-----------------OR------------------

# password = ""
# for i in range(pass_len):
#     password += random.choice(val)

print("your random password is:",password)