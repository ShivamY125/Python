chai_types= {"Masala": "Spicy", "Ginger": "Zesty", "Green": "Mild", "Cardmom": "Strong"}

print(chai_types)

print(chai_types["Masala"])

print(chai_types.get("Ginger"))

# Change items in dictinary

chai_types["Green"] = "Fresh"

print(chai_types)

for chai in chai_types:
    print(chai, "+", chai_types[chai])

    # If we will just print chai it prints keys
    # To print value :- chai_types[chai] we will print this.

for key, values in chai_types.items():
    print(key, values)

if "Masala" in chai_types:
    print("I have masala chai")

print(len(chai_types))
# As each key value pair is known as items so there are four items.

# to add one more item.
chai_types["east grey"] = "Citrus"

print(chai_types)

# We also have pop method in dictinary but we need to give key here which needs to be poped.
print(chai_types.pop('Masala'))
# As in dictinary there is no seq .
print(chai_types)

del chai_types["Green"]

print(chai_types)

chai_types_copy = chai_types.copy()


# We will create multiple dictinary one inside another.

tea_shop = {
    "chai" : {"masala": "spicy", "Ginger": "zesty"},
    "biscuit": {"1": "parleg","2":"goodday"}
}

print(tea_shop)
# if we want to call dictinary inside dictinary.

print(tea_shop["chai"]["Ginger"])


squared_num= {x: x**2 for x in range(10)}

print(squared_num)

# now we will try to create Dictinary from list(key) and default_value.

keys = ["masala","Ginger","Lemon"]

default_value = "Delicious"

default_val = ["good","niuce","super"]



# to map one on one value we can do like :- 


new_dise = {k:v for k, v in zip(keys, default_val)}

print(new_dise)




