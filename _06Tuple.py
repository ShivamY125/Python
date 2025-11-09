tea_types= ("Balck", "Green", "Lemon","Oolong")

print(tea_types)
print(tea_types[1])
print(tea_types[-1])
print(len(tea_types))
# Tuple is immutable.
print(tea_types)

if 'Green' in tea_types:
    print("Green tea is good")