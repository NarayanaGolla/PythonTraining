import re
text = "The agent's phone number is 408-555-1234"

123
#pattern = '408-555-1234'
#pattern = r'\d\d\d-\d\d\d-\d\d\d\d'
pattern = r'\d{3}-\d{3}-\d{4}'
match = re.search(pattern , text)
print(match.group())

phone_pattern=re.compile(r'(\d{3})-(\d{3})-(\d{4})')
results = re.search(phone_pattern , text)

# Ensure `results` is not None before accessing group()
if results:
    print(results.group())
    print(results.group(1))
else:
    print("No match found")