# Module-3
# 🧹 Strings-Remove Nth Index Character from a String

## 🎯 Aim
To write a Python program that accepts a string and removes the character at a specified index.

## 🧠 Algorithm
1. Define a function named `remove` that takes the input string as an argument.
2. Read the index `n` from the user input.
3. Initialize an empty string `a` to store the new string.
4. Iterate over each index of the string using a `for` loop.
5. Check if the current index `i` is not equal to `n`.
6. If `i != n`, append the character at index `i` to string `a`.
7. After the loop, return the modified string `a`.
8. Print the final result.

## 💻 Program

```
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
```

## Output
<img width="1237" height="169" alt="image" src="https://github.com/user-attachments/assets/d5b5e06e-9e6c-4596-916f-7793870de6ba" />

## Result
A Python program that accepts a string and removes the character at a specified index is written successfully.
