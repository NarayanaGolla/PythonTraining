"""
Write the solution without using re or isalnum().
"""

text = "Narayana@Python#2026!Fast_API"
result = ""

for char in text:
    if ('a' <= char <= 'z' or
        'A' <= char <= 'Z' or
        '0' <= char <= '9'):

        result += char

print(result)

text = "Narayana@Python#2026!Fast_API"

result = ''.join(
    char for char in text
    if char.isalnum()
)

print(result)

"""
NarayanaPython2026FastAPI
"""