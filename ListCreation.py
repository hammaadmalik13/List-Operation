list_num = []
print("Enter 10 any numbers")
for i in range(10):
    num = float(input("Enter numbers:"))
    list_num.append(num)

print("List:", (list_num))
print("length:",len(list_num))
print("Maximum:",max(list_num))
print("Minimum:",min(list_num))

print("\nlist in reverse order:")
print(list_num[:: -1])
