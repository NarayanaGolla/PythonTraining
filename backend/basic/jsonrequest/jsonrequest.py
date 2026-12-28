import json
from collections import Counter

data = {
    "name": "Narayana",
    "details": {
        "age": 30,
        "city": "Bangalore"
    }
}

print(json.dumps(data))
print(json.dumps(data, indent=4))

if data:
   response = json.dumps(data)
   parsed_data = json.loads(response)
   name = parsed_data["name"]
   count_string = {}
   for word in name:
       count_string[word] = count_string.get(word , 0) +1

   print(count_string)

   print(Counter(name))