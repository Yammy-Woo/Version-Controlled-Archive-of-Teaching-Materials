import json
import re
from tika import parser

def main():
    contents = {}
    with open("utils/make-scripts/allMaterials.json", newline="") as f:
        files = json.load(f)
        for file in files:
            if file["file"] == "README.md" or file["file"] == "scratchpad.md": continue

            content = getContent(file)
            if "src/markdown/assignments" in file["path"]:
                if "assignment" in contents:
                    contents["assignment"] += content
                else: contents["assignment"] = content

            elif "notebooks/exercises" in file["path"]:
                if "exercises" in contents:
                    contents["exercises"] += content
                else: contents["exercises"] = content
            
            elif "notebooks" in file["path"]:
                if "notebooks" in contents:
                    contents["notebooks"] += content
                else: contents["notebooks"] = content
            
            else:
                week = file["file"].split("_")[0][:2]
                if week.isdigit() and int(week) <= 13:
                    if "week" + week in contents:
                        contents["week" + week] += content
                    else: contents["week" + week] = content
                else:
                    if "content" in contents:
                        contents["content"] += content
                    else: contents["content"] = content

        for name, content in contents.items():
            with open("trainingData/" + name + ".txt", "w") as f:
                f.write(content)
        print("Training data is gathered and stored in trainingData/.")
            
def getContent(file):
    content = ""
    if file["file"].endswith(".md"):
        try:
            with open(file["path"] + file["file"], newline="") as f:
                lines = f.read()
                content += f'Document Title: {file["name"]}\n'
                content += re.sub("<style>(\\s|.)*</style>", "", lines)
                content += "\n"

        except: print("Failed to open", file["path"] + file["file"])

    elif file["file"].endswith(".pptx"):
        try:
            with open(file["path"] + file["file"].replace(".pptx", ".json"), newline="") as f:
                slides = json.load(f)
                content += f'Slide Title: {file["name"]}\n'
                for slide in slides:
                    content += f'Slide {slide["slide"]}\n'
                    for text in slide["text"].values():
                        content += text["content"]
                    content += "\n"

        except: print("Failed to open", file["path"] + file["file"].replace(".pptx", ".json"))

    elif file["file"].endswith(".ipynb"):
        try:
            with open(file["path"] + file["file"], newline="") as f:
                lines = json.load(f)
                content += f'Document Title: {file["name"]}\n'
                for cell in lines["cells"]:
                    content += "".join(cell["source"]) + "\n"
                content += "\n"
                        
        except: print("Failed to open", file["path"] + file["file"])

    elif file["file"].endswith(".pdf"):
        try:
            raw = parser.from_file(file["path"] + file["file"])
            content += f'Document Title: {file["name"]}\n'
            content += raw['content'].lstrip()
            content += "\n"

        except: print("Failed to open", file["path"] + file["file"])

    return content

if __name__ == "__main__":
  main()