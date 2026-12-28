"""
Display only those characters which are present at an even index number in given string.
"""
mystring = "pynative"
#stringslice= mystring[0:len(mystring):2]
stringslice= mystring[0::2]
for word in stringslice:
    print(word)