from pathlib import Path

path = Path(__file__).parent/'expressions.txt'
content = path.read_text()
lines = content.splitlines()

# parting everthing in the line (exp. "2" "+" "3")
for line in lines:
    parts = line.split(" ")
    #the draft for the final result => must start anew every time (to count the result for every line)
    first_result = []

    for idx, part in enumerate(parts):
        #part in line would search the part in the line but with [] it's the same as "==" for each
        if part in ["*", "/"]:
            if part == "*":
                multiplication = float(parts[idx - 1]) * float(parts[idx + 1])
                #when we from "2 + 3 * 4" have already "2" "+" and "3" we're replacing 3 with reslut of multiplication
                first_result[-1] = multiplication 
            else:
                dividation = float(parts[idx - 1]) / float(parts[idx + 1])
                first_result[-1] = dividation
            #for both dividation and multiplication (to remove the second number that was earlier in our mult/ or div)
            del parts[idx + 1]
        else: 
            first_result.append(part)


    final_result = float(first_result[0])
    for ind, part in enumerate(first_result):
        if part in ["+", "-"]:
                if part == "+":
                    # from "2 + 12" we already have 2 as final_result and now we need to add 12
                    final_result += float(first_result[ind + 1])
                else:
                    final_result -= float(first_result[ind + 1])
    print(final_result)
    