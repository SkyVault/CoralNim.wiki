import os, json

def generateMarkdownFromJsondoc(jsonData, outfile):
    nimbleModule = (jsonData["nimble"])

    name = outfile.split('.md')[0]

    # TODO(Dustin): Support macros, functions, destructors and methods

    types = f"## Types\n"
    consts = f"## Constants\n"
    procs = f"## Procedures\n"
    templates = f"## Templates\n"

    entries = jsonData["entries"]

    for entry in entries:
        type_ = entry["type"]

        if type_ == "skType":
            if 'description' in entry:
                types += f"{entry['description']}\n"
            types += f"```nim\n{entry['code']}\n```\n"
        elif type_ == "skProc":
            if 'description' in entry:
                procs += f"{entry['description']}\n"
            procs += f"```nim\n{entry['code']}\n```\n"
        elif type_ == "skTemplate":
            if 'description' in entry:
                templates += f"{entry['description']}\n"
            templates += f"```nim\n{entry['code']}\n```\n"
        elif type_ == "skConst":
            if 'description' in entry:
                consts += f"{entry['description']}\n"
            consts += f"```nim\n{entry['code']}\n```\n"
        else:
            print(f"Unsupported sk type: {type_}")

    out = f"# {name}\n\n{types}\n\n{procs}\n\n{templates}"

    with open(f"./{outfile}", "w") as f:
        f.write(out)

if __name__=="__main__":
    for file in os.listdir("."):
        if file.endswith(".json"):
            dmp = None
            with open(file, 'r') as f:
                dmp = f.readline()

            jsonData = json.loads(dmp)

            outputPath = os.path.basename(file)
            outputPath = outputPath.replace('.json', '.md')
            generateMarkdownFromJsondoc(jsonData, outputPath)
