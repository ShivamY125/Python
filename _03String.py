chai = "LemonChai"

print(chai)

slice_chai = chai[0:3]
print(slice_chai)
print(chai[-1])

numlist = "0123456789"
print(numlist[0:10:2])
# suppose we ahve string we wanrt to convert it into set .
chai = "lemon,mint,ginger,cardomom"

print(chai.split(","))

# suppose we need to fetch the character or string.

chai = "Masala Chai"
print(chai.find("Chai"))

# if we want to find count of occurence

chai = "Masala Chai Chai Chai Chai chai"

print(chai.count("Chai"))

# addign variable sin string.
chai_type = "hebiscus"
quantity = 4
order = "I ordered {} cups of {} chai"

print(order.format(quantity,chai_type))

# from set to string

set_cahi = ["Lemon", "Mint", "Ginger", "Cardomom"]
print("".join(set_cahi))
# whatever you will give in "" acc to that string will change .
print(", ".join(set_cahi))
print("-".join(set_cahi))
print("_".join(set_cahi))
print("' ".join(set_cahi))

# lenght of String

Chai = "kadak Chai"
print(len(Chai))
for i in Chai:
    print(i, end="")
print(end="\n")
print("kadak" in Chai)


