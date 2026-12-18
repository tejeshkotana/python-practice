d = {"a": 1, "b": 2}
d["b"] = 2
print(d)
print(d.get("z", 0), list(d.keys()))
for k, v in d.items():
    print(k, v)
print(list(d.values()))
print(list(d.items()))
d.update({"b": 2, "a": 9})
print(d)
d.setdefault("b", 5)
d.setdefault("a", 9)
print(d)
print(dict.fromkeys(["x", "y"], 0))
print(d.popitem(), d)
d.clear()
print(d)
d2 = d.copy()
d2["a"] = 9
print(d, d2)
print({x: x * x for x in range(3)})
