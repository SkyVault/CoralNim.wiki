import os, json

if __name__=="__main__":
    for file in os.listdir("."):
        if file.endswith(".json"):
            dmp = None
            with open(file, 'r') as f:
                dmp = f.readline()

            if dmp is not None:
                with open(file, 'w') as f:
                    json.dump(dmp, f)


