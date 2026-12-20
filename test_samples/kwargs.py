from debug import dbg

x = dbg(3, four=4)
xs = dbg(5, 6, seven=7, eight=8)

print(x)
print(xs)

y = dbg(nine=9)
assert y is None

weird_kwargs = {"one with spaces": 1, "=": "equals"}
z = dbg(**weird_kwargs)
assert z is None
