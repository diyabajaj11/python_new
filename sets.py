d=set()
print(type(d))
d.add(1)
d.add(2)
print(d)

s={1,1,1,1,23,4,"diya"}
print(s)
#s.clear()
s.remove(1)
print(s)
s.pop()
print(s)

set={1,2,3,[2,3],"hary"}
set.update([2,3],[4,7])
print(set)