#Strings-Remove Nth Index Character from a String
def remove(input_str):
    n = int(input())
    a = ""
    for i in range(len(input_str)):
        if i != n:
            a += input_str[i]
    return a
text = input("Enter a string: ")
result = remove(text)
print(result)