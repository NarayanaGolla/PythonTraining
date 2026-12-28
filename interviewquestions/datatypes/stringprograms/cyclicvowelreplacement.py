name = "afobai"
vowels = "aeiou"


output = ""

for char in name:
    if char in vowels:
        index = vowels.index(char)
        output += vowels[(index + 1) % len(vowels)]
    else:
        output += char

print(output)


# a -> e
# o -> u
# a -> e
# i -> o


"""
efubeo


a
 a = true
  index=0
  output = output + vowels[(0+1) % len(vowels)]
         = "" + vowels[1%5]
         = "" + vowels[1]
         ="" + e
         =e
 

"""