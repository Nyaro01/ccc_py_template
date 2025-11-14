from output_formater import generate_output
import os

#---- coding area
def process_input(inp: str) -> str:

    lines = inp.strip().splitlines()
    output=""
    for i in range(len(lines)-1):
        sum=0
        numbers = lines[i+1].split()
        for number in numbers:
            sum += int(number)
        if i < len(lines)-2:
            output += str(sum)+"\n"
        else:
            output += str(sum)
    return output

#----
if __name__ == "__main__":
    generate_output(os.path.splitext(os.path.basename(__file__))[0])