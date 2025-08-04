
elements = []

input = [5, 2, "C", "D", "+"]

for i in input:
    
    if i == "C":
        elements.pop()
    elif i == "D":
        new_i = elements[len(elements) - 1] * 2
        elements.append(new_i)
    elif i == "+":
        result = elements[len(elements) - 1] + elements[len(elements) - 2]
        elements.append(result)
    else:
        elements.append(i)

output = 0

for e in elements:
    output += e

print(output)