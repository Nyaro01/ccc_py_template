import os
import importlib

def generate_output(level):
    module = importlib.import_module(f"levels.{level}")
    process_input = module.process_input

    # creates a output directory if it doesn't exist already
    output_dir = os.path.join("../output", level)
    os.makedirs(output_dir, exist_ok=True)
    print(f"Output folder ready at: {output_dir}")

    l = os.listdir(f"../data/{level}")
    for i in l:
        if not i.endswith(".in"):
            continue
        with open(f"../data/{level}/{i}", "r") as f:
            content = f.read()
            result = process_input(content)
            with open(f"../output/{level}/{i}", "w") as out:
                out.write(result if result else "")

