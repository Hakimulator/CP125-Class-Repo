# Lab 01 Exercise 3: Secure Vault System
def validate_entry(name, pin):
    entry= bool(name=="Director" and pin==1122 or name=="Security" and pin==9900)
    return entry