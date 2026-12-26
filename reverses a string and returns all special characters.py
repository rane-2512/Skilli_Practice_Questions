def reverse_string(s):
    rev = s[::-1]
    special = ""

    for i in s:
        if not i.isalnum() and i != " ":
            special += i

    return rev, special


s = "Hello@123#World!"
rev, special = reverse_string(s)

print("Reversed String:", rev)
print("Special Characters:", special)
