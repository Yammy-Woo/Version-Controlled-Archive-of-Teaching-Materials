import csv
import sys
import json
import re
from checkLinks import checkStatus, checkDocs, checkPath

sys.path.insert(0, 'utils/checkLinks/scripts')

fields = ["filename", "location", "slide", "type", "content", "title", "status", "reason", "url"]
gitlabLink = "https://gitlab.computing.dcu.ie/wooh2/2023-ca273-materials/-/blob/main/"
checked = {}

def getFiles(target = None):
    files = []
    if (target is None):
        if (len(sys.argv) > 1):
            target = " ".join(sys.argv[1:]).strip("/") + "/"
        else:
            target = "src/slides/"
    
    with open("utils/getSlides/scripts/slides.json", newline="") as jsonFile:
        slides = json.load(jsonFile)
        for slide in slides:
            if (target == slide["path"] + slide["file"]):
                files = [target]
                break

            if (target in slide["path"] or
                target == slide["file"] and slide["path"] == "./"
            ):
                files.append(slide["path"] + slide["file"])

    return files

def findSlidesLinks(target = None):
    files = getFiles(target)

    fails = []

    for file in files:
        with open(file.replace(".pptx", ".json"), newline="") as jsonFile:
            links = {}
            slides = json.load(jsonFile)

            for slide in slides:
                for _, textContent in slide["text"].items():
                    for url, info in textContent["links"].items():
                        content = textContent["content"][info["startIndex"]: info["endIndex"]]
                        link = setLink(file, slide["slide"], content, url)
                
                        links.setdefault(link["filename"], []).append(link)

                        if "reason" in link and link["reason"] != "":
                            fails.append(link)

            for key in links:
                with open("utils/checkLinks/links-csv/slides/" + key.replace(".pptx", ".csv"), 'w') as csvfile:
                    writer = csv.DictWriter(csvfile, fieldnames=fields)
                    writer.writeheader()
                    writer.writerows(links[key])

    return fails

def setLink(file, slide, content, url):
    link = {}
    link["filename"] = file.split("/")[-1]
    link["location"] = file
    link["url"] = url
    link["type"] = "link"
    link["slide"] = slide
    link["content"] = content

    if link["url"] in checked:
        link = checked[link["url"]]
    else:
        if (re.match(r".*@[mail]*dcu.ie", link["url"])):
            pass
        elif (re.match(r"https://(docs|drive).google.com/.*", link["url"])):
            link = checkDocs(link)
        elif (re.match(r"(../)*(src|notebooks)/.*", link["url"])):
            link = checkPath(link)
        else:
            link = checkStatus(link)
    
    checked[link["url"]] = link

    return link

if __name__ == "__main__":
    findSlidesLinks()