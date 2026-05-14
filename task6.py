import re


def validate_password(pw):
    if len(pw) < 8:
        return False
    if not re.search(r"[A-Z]", pw):
        return False
    if not re.search(r"\d", pw):
        return False
    if not re.search(r"[!@#$%]", pw):
        return False
    return True


print("Task 6.1 - re.search for a version number")
match = re.search(r"\d+\.\d+", "Welcome to Python 3.11")
print("Matched:", match.group())

print("\nTask 6.2 - re.match for username")
pattern = r"^[A-Za-z]\w{2,}$"
usernames = ["mats_123", "1bad", "ok", "Hello_World", "_nope"]
for name in usernames:
    result = re.match(pattern, name)
    print(name, "->", "valid" if result else "invalid")

print("\nTask 6.3 - re.findall for emails")
text = "Contact us at support@aitu.edu.kz or admin@python.org for help."
emails = re.findall(r"[\w.+-]+@[\w-]+\.[\w.-]+", text)
print("Emails found:", emails)

print("\nTask 6.4 - re.sub to censor phone numbers")
text = "Call 701-234-5678 or 727-987-6543 for support."
censored = re.sub(r"\d", "*", text)
print(censored)

print("\nTask 6.5 - validate_password")
samples = ["Abcdef1!", "short1!", "nouppercase1!", "NoDigits!!", "NoSpecial1", "Strong#Pass9"]
for pw in samples:
    print(pw, "->", validate_password(pw))
