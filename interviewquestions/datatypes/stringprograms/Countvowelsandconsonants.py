text = "python programming"

vowels = "aeiou"
v_count = 0
c_count = 0

for char in text.lower():
    if char.isalpha():
        if char in vowels:
            v_count += 1
        else:
            c_count += 1

print("Vowels:", v_count)
print("Consonants:", c_count)

"""

print("Python".isalpha())
# True

print("HelloWorld".isalpha())
# True

print("Python123".isalpha())
# False

print("Hello World".isalpha())
# False

print("Python@".isalpha())
# False

print("12345".isalpha())
# False
"""