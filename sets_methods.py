s1={1,2,3}
s2={2,3,4}
print(s1.union(s2))

print(s1.intersection(s2))
s1.add(8)
print(s1)

print(s1.difference(s2))
print({1,3}.issubset(s1))
print(s1.issuperset({1,2}))