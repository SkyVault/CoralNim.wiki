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
        desc_ = ""
        code_ = ""

        if 'description' in entry:
            desc_ = f"##{entry['description']}\n"

        if 'code' in entry:
            code_ = f"{entry['code']}"

        if code_.endswith('\n'):
            code_ = code_[:len(code_)-2]

        if type_ == "skType":
            types += f"```nim\n{desc_}{code_}\n```\n"

        elif type_ == "skProc":
            procs += f"```nim\n{desc_}{code_}\n```\n"

        elif type_ == "skTemplate":
            templates += f"```nim\n{desc_}{code_}\n```\n"

        elif type_ == "skConst":
            consts += f"```nim\n{desc_}{code_}\n```\n"

        else:
            print(f"Unsupported sk type: {type_}")

    out = f"# {name}\n{types}\n{consts}\n{procs}\n{templates}"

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
