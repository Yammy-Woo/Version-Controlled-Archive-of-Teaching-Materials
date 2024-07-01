import sys
import os
import json

def getInputs(nb = False):
    target = sys.argv[1]
    destination = sys.argv[2].strip("/") + "/" if sys.argv[2] != "" else ""
    inputs = []
    if nb and target.endswith(".ipynb") and os.path.isfile(target):
        inputs = [target]
    elif not nb and target.endswith(".md") and os.path.isfile(target):
        inputs = [target]
    else:
        with open("utils/make-scripts/allMaterials.json", newline="") as f:
            files = json.load(f)
            for file in files:
                if file["file"] == "README.md" or file["file"] == "scratchpad.md":
                    continue
                elif nb and file["file"].endswith(".ipynb") and (target == "" or target == "./" or target in file["path"]):
                    inputs.append(file["path"] + file["file"])
                elif not nb and file["file"].endswith(".md") and (target == "" or target == "./" or target in file["path"]):
                    inputs.append(file["path"] + file["file"])

    if (len(inputs) > 0):
        if destination != "":
            if not os.path.isdir(destination):
                os.mkdir(destination)

    return (inputs, destination)