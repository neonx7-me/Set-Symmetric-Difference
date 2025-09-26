a = set(input("Enter first list of items: ").split())
b = set(input("Enter second list of items: ").split())
diff = a.symmetric_difference(b)
print("Symmetric Difference:", diff)
