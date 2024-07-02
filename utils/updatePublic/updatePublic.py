import json
import subprocess
import sys
import os
import re
from updateSlidesLinks import updateSlidesLinks 

target = None
if len(sys.argv) >= 2 and sys.argv[1] != "":
    target = sys.argv[1]

with open("utils/make-scripts/allMaterials.json") as f:
    try:
        allMaterials = json.load(f)
    except: allMaterials = []

def main():
    publicRepos = []
    if len(sys.argv) >= 3 and sys.argv[2] != "":
        subprocess.run(["git", "submodule", "add", "--force", sys.argv[2]], cwd="public/")
        publicRepos.append("public/" + sys.argv[2].split("/")[-1].strip(".git") + "/")
    elif len(sys.argv) >= 4 and sys.argv[3] != "":
        publicRepos.append("public/" + sys.argv[3] + "/")
    else:
        publicRepos = ["public/" + publicRepo + "/" for publicRepo in [dir for dir in os.listdir("public/") if os.path.isdir("public/" + dir)]]
    
    if (len(publicRepos) == 0):
        print("No public repository found. Please add a public repository first.")
        exit(0)

    with open("public/public.json", newline="") as f:
        try:
            folders = json.load(f)
        except: folders = {}

    for publicRepo in publicRepos:
        repo = publicRepo.split("/")[1]
        print("Updating", repo)

        if (not os.path.exists(publicRepo)):
            print("Public repository not found.")
            exit(0)

        if not (len(sys.argv) >= 5 and sys.argv[4] == "publish") and repo in folders:
            publicLink = folders[repo]["link"]
            subprocess.run(["rm", "-fR", "public/temp/"])
            subprocess.run(["mkdir", "-p", "public/temp/"])
            subprocess.run(["mkdir", "-p", "public/temp/images/"])
            makeDirectory("public/temp/", folders[repo], publicRepo, publicLink)
            
            subprocess.run(["rm", "-fR", publicRepo])
            subprocess.run(["mv", "public/temp/", publicRepo])
        else:
            publicLink = sys.argv[2] if len(sys.argv) >= 3 and sys.argv[2] != "" else folders[repo]["link"]
            subprocess.run(["mkdir", "-p", publicRepo + "images/"])

            content = walkDirectory(publicRepo, publicLink)
            content["link"] = publicLink
            with open("public/public.json", "w") as f:
                folders[repo] = content

                json.dump(folders, f, indent=4)

        subprocess.run(["git", "pull"], cwd=publicRepo)
        subprocess.run(["git", "add", "."], cwd=publicRepo)
        subprocess.run(["git", "commit", "-m", "'Added files'"], cwd=publicRepo)
        subprocess.run(["git", "push"], cwd=publicRepo)

        with open("utils/make-scripts/allMaterials.json", "w") as f:
            json.dump(allMaterials, f, indent=4)

def walkDirectory(dir, publicLink, publicRepo = None):
    if (publicRepo is None): publicRepo = dir
    content = sorted(os.listdir(dir))
    files = [] 
    folders = {}
    for f in content:
        if f == "README.md":
            files.append(dir + f)
        if os.path.isfile(dir + f):
            file = findPath(f)
            files.append(file or dir + f)
            updateAllMaterials(publicRepo, file, (dir + f).lstrip(publicRepo))

            if (f.endswith(".md") or 
                f.endswith(".ipynb") and 
                not os.path.exists(publicRepo + "images/" + f.split("/")[-1].split(".")[0])
            ):
                uploadImages(publicRepo, f)
                changeImgPath(publicRepo, dir + f)

            elif (f.endswith(".pptx")):
                updateSlidesLinks(publicRepo, publicLink, file, dir + f)

        elif os.path.isdir(dir + f) and f != "images":
            folders[f] = walkDirectory(dir + f + "/", publicLink, publicRepo)
    return {
        "files": files,
        "folders": folders
    }

def makeDirectory(dir, folders, publicRepo, publicLink, publicJson = None):
    if (publicJson is None): publicJson = folders

    files = []
    if isinstance(folders, list):
        files = folders
    elif ("files" in folders):
        files = folders["files"]
    for file in files:
        if (not os.path.exists(file) or not os.path.isfile(file)): 
            print(f'\nThe file {file} does not exist or has been moved.\n')
            continue
        fileName = file.split("/")[-1]
        subprocess.run(["cp", file, dir + fileName])
        updateAllMaterials(publicRepo, file, (dir + fileName).lstrip("public/temp/"))

        if (file.endswith(".md") or file.endswith(".ipynb")):
            uploadImages("public/temp/", file)
            changeImgPath("public/temp/", dir + fileName, publicJson)
        
        if (file.endswith(".pptx")):
            updateSlidesLinks(publicRepo, publicLink, file, dir + fileName)

    if ("folders" in folders):
        for folderName, folderContent in folders["folders"].items():
            if (target is not None and folderName != target):
                continue
            folderName = folderName.strip("/") + "/"
            subprocess.run(["mkdir", "-p", dir + folderName])

            makeDirectory(dir + folderName, folderContent, publicRepo, publicLink, publicJson)

def uploadImages(dir, file):
    fileName = file.split("/")[-1].split(".")[0]
    if (os.path.exists("images/" + fileName) and fileName != "" and fileName != "README"):
        subprocess.run(["cp", "-r", "images/" + fileName, dir + "images/" + fileName])

def findPath(file):
    for root, _, files in os.walk("src/"):
        for name in files:
            if name == file:  
                return os.path.join(root, name)

    for root, _, files in os.walk("notebooks/"):
        for name in files:
            if name == file:  
                return os.path.join(root, name)
    return None

def changeImgPath(publicRepo, file, publicJson = None):
    with open(file, newline="", encoding="utf8") as f:
        lines = f.read()
        path = "../" * (len(file.split("/")) - 1) + "images/"
        matches = re.findall(r'!\[image\]\(.*images/.*\)', lines)
        if matches is not None:
            for m in matches:
                lines = lines.replace(m, re.sub(r"(../)*images/", path, m))

        matches = re.findall(r'(\[.*\]\(\.\.\/+.*\))', lines)
        matches = [link for link in matches if "images/" not in link]
        for m in matches:
            filePath = m.split("../")[-1].rstrip(")")
            
            flag = True

            if publicJson:
                newFilePath = findFile(filePath, publicJson)
                if newFilePath:
                    lines = lines.replace(m, m.replace("../", "").replace(filePath, "../" * (len(file.replace("public/temp/", "").split("/")) - 1) + newFilePath))
                    flag = False
            else:
                for dirpath, _, files in os.walk(publicRepo):
                    for f in files:
                        if f == filePath.split("/")[-1]:
                            lines = lines.replace(m, m.replace("../", "").replace(filePath, os.path.join(dirpath, f).replace("public/temp/", "")))
                            flag = False
                            break
            
            if flag:
                print(f"\nThe file {file} contains a link to {filePath}. Please modify the link if necessary.")

        with open(file, "w", encoding="utf8") as f:
            f.write(lines)

def findFile(target, folders):
    files = []
    if isinstance(folders, list):
        files = folders
    elif "files" in folders:
        files = folders["files"]

    for file in files:
        if file == target:
            return file.split("/")[-1]
    
    if "folders" in folders:
        for folder, folderContent in folders["folders"].items():
            file = findFile(target, folderContent)
            if file:
                return folder + "/" + file
    
    return None

def updateAllMaterials(publicRepo, file, path):
    for material in allMaterials:
        if material["path"] + material["file"] == file:
            if "public" not in material: material["public"] = {}
            material["public"][publicRepo] = path


if __name__ == "__main__":
  main()