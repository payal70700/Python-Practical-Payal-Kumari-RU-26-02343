# Name: Payal Kumari | Roll No: RU-26-02343 | Unit: 1 | Question: 1.2
import string

paragraph = input("Enter a paragraph: ")
password = input("Enter a password: ")
email = input("Enter your email: ")
phone = input("Enter your phone number: ")

words = paragraph.split()
sentences = [s for s in paragraph.replace("!", ".").replace("?", ".").split(".") if s.strip()]

print("\n--- TEXT REPORT ---")
print("Words:", len(words))
print("Sentences:", len(sentences))
print("Characters:", len(paragraph))
print("Uppercase:", sum(c.isupper() for c in paragraph))
print("Lowercase:", sum(c.islower() for c in paragraph))
print("Digits:", sum(c.isdigit() for c in paragraph))
print("Spaces:", paragraph.count(" "))
print("Special symbols:", sum(not c.isalnum() and not c.isspace() for c in paragraph))

palindromes = []
for word in words:
    clean = word.strip(string.punctuation).lower()
    if len(clean) > 1 and clean == clean[::-1]:
        palindromes.append(clean)
print("Palindrome words:", palindromes)
print("Reversed words:", [word[::-1] for word in words])

if "@" in email:
    local, domain = email.split("@", 1)
    masked_email = local[:2] + "*" * max(0, len(local) - 2) + "@" + domain
else:
    masked_email = "Invalid email"
masked_phone = "*" * max(0, len(phone) - 4) + phone[-4:]
print("Masked email:", masked_email)
print("Masked phone:", masked_phone)

rules = [
    len(password) >= 10,
    any(c.isupper() for c in password) and any(c.islower() for c in password),
    any(c.isdigit() for c in password),
    any(not c.isalnum() and not c.isspace() for c in password),
    " " not in password
]
print("\n--- PASSWORD REPORT ---")
for number, passed in enumerate(rules, 1):
    print(f"Rule {number}: {'Passed' if passed else 'Failed'}")
score = sum(rules)
print("Password strength:", score, "/ 5")
print("Strong" if score == 5 else "Medium" if score >= 3 else "Weak")
