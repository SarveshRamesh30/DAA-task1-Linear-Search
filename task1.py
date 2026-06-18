arr = [10, 20, 30, 40, 50]
x = int(input("Enter element to search: "))

for i in range(len(arr)):
    if arr[i] == x:
        print("Element found at position", i + 1)
        break
else:
    print("Element not found")