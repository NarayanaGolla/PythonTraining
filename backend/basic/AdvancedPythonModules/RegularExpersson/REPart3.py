import re
match = re.search(r'cat|dog' , 'The dog is here')
match = re.findall(r'at' , 'The cat in the hat sat there.')
match = re.findall(r'.at' , 'The cat in the hat sat there.')
match = re.findall(r'...at' , 'The cat in the hat went splat.')


match = re.findall(r'^\d' , '1 is number')#1
match = re.findall(r'^\d' , 'The 1 is number')#[]


match = re.findall(r'\d$' , '1 is number')#[]
match = re.findall(r'\d$' , 'The number is 1')#1

phrase = 'There is 3 numbers 34 inside 5 this sentence'
#pattern = r'[^\d]'
pattern = r'[^\d]+'
match = re.findall(pattern , phrase)

test_phrase = 'There is string! But it has punctuation. How can we remove it.'
#pattern = r'[^!.&]+'
pattern = r'[^!.&]+ '
clean = re.findall(pattern , phrase)
print(' '.join(clean))


text = 'Only find the hypen-words in this sentence. But you do not know how long-ish they are'
pattern= r'[\w]+-[\w]+'
clean = re.findall(pattern , text)

