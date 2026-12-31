
def string_sum(s):
    total = 0
    current = ""

    for ch in s:
        if ch.isdigit():
            current += ch

        elif current:
            total += int(current)
            current = ""

    if current:
        total += int(current)

    return total


# Main program
s = "abc12xyz34p5"

result = string_sum(s)

print("Sum of numbers:", result)
