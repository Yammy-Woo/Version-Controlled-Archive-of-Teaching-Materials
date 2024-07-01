import csv
import re
import sys
from checkLinks import checkStatus, checkDocs, checkPath
from checkSlidesLinks import findSlidesLinks

sys.path.insert(0, 'utils/checkLinks/scripts')
fields = ["filename", "location", "line", "type", "content", "title", "status", "reason", "url"]
output = "\n\n---------------------------------------------"

def updateLinks(target = None):
    file = open("utils/checkLinks/scripts/links.txt", "r")
    lines = file.read()
    file.close()
    if (lines.rstrip() == ""): return
    
    fails = findSlidesLinks(target)
    checked = {}
    links = {}
    lines = lines.rstrip("\n").split("\n")

    if (len(lines) > 0):
        for line in lines:
            if (line.strip() == ""): continue

            line = line.split(":")
            link = {}
            link["filename"] = line[0].split("/")[-1]
            link["location"] = line[0]
            link["line"] = line[1]

            linkContent = ":".join(line[2:]).split("](")
            link["content"] = linkContent[0].split("[")[1]
            link["url"] = linkContent[1].split(")")[0]
            link["type"] = "image" if link["content"] == "image" else "link"

            if link["url"] in checked:
                link = checked[link["url"]]
            else:
                if (link["type"] == "image"):
                    link["url"] = link["url"].replace("../", "")
                elif (re.match(r".*@[mail]*dcu.ie", link["url"])):
                    pass
                elif (re.match(r"https://(docs|drive).google.com/.*", link["url"])):
                    link = checkDocs(link)
                elif (re.match(r"(../)*(src|notebooks)/.*", link["url"])):
                    link = checkPath(link)
                else:
                    link = checkStatus(link)
    
            if "reason" in link and link["reason"] != "":
                fails.append(link)
            
            checked[link["url"]] = link
            links.setdefault(link["filename"], []).append(link)
        
        for key in links:
            with open("utils/checkLinks/links-csv/" + key.replace(".md", ".csv"), 'w') as csvfile:
                writer = csv.DictWriter(csvfile, fieldnames=fields)
                writer.writeheader()
                writer.writerows(links[key])

    with open("utils/checkLinks/failed-links.csv", 'w') as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=["filename", "location", "slide", "line", "type", "content", "title", "status", "reason", "url"])
        writer.writeheader()
        writer.writerows(fails)
        csvfile.close()

    if (len(fails) > 0):
        print(output)
        print(len(fails), "possibily failed links found.")
        print("See utils/checkLinks/failed-links.csv for more information of failed links.")
    else:
        print("\nAll links have been successfully checked and are functioning correctly. No broken links were found.")

if __name__ == "__main__":
    updateLinks()
    