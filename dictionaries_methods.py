marks={
    "diya":98,
    "riya":99,
    "shreya":100,
    10:"hary"
}
print(marks)
print(marks.items())
print(marks.keys())
print(marks.values())
marks.update({"hary":99})
print(marks)

print(marks.get("har4y")) #none
# print(marks["har6y"]) # error
val=marks.pop("diyaa",9)
print(val)

value=marks.popitem() #LILO
print(value)