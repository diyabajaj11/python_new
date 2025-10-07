from bisect import insort


friends=["apple",44.4,False,7]

print(friends[0])

friends[0]="grape"
print(friends[0])
print(friends[0:7])
print(friends.append("haryy"))
print(friends)

l1=[3,2,5,4,77,89,1]
# l1.sort()
l1.reverse()
l1.insert(3,3333)
print(l1)
l1.pop(2)
print(l1)
l1.remove(5)
print(l1)