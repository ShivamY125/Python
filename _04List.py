tea_varities = ["Black", "milk", "green", "oolong", "herbal"]

print(tea_varities[-3])

print(tea_varities[:2])
print(tea_varities[3])
tea_varities[3] = "herbal tea"
print(tea_varities[3])

print(tea_varities[1:1])

for tea in tea_varities:
    print(tea, end=",")
print(end="\n")

if "oolong" in tea_varities:
        print("I have oolong")
else:
        print("I dont have")

print(tea_varities)
tea_varities.pop()
# remvoe the last one.
# tea_varities.remove()
# whatever you metioninside it will get removed.
# tea_varities.insert(position, value)
# we specify at whta position we have to insert what.

tea_varities_copy = tea_varities.copy()


squared_num = [x**2 for x in range(10)]
# It is doing like :- 
# for x in range(10): and each x is getting its  square.


print(squared_num)