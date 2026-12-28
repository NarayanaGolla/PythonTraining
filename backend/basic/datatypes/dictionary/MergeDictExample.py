a = {'a': 1, 'b': 2}
b = {'b': 1, 'c': 2}

c = {
    key: a.get(key, 0) + b.get(key, 0)
    for key in a.keys() | b.keys()
}

print(c)