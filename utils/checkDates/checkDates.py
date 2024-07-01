import csv
import json
import sys
import re
import os

days = {"Mon": ["Mon", "Monday"],
        "Tue": ["Tue", "Tuesday"], 
        "Wed": ["Wed", "Wednesday"], 
        "Thu": ["Thu", "Thur", "Thursday"], 
        "Fri": ["Fri", "Friday"],
        "Sat": ["Sat","Saturday"], 
        "Sun": ["Sun", "Sunday"]
        }
months = {"Jan": ["Jan", "January"], 
          "Feb": ["Feb", "February"], 
          "Mar": ["Mar", "March"], 
          "Apr": ["Apr", "April"], 
          "May": ["May"], 
          "Jun": ["Jun", "June"], 
          "Jul": ["Jul", "July"], 
          "Aug": ["Aug", "August"], 
          "Sep": ["Sep", "September"], 
          "Oct": ["Oct", "October"], 
          "Nov": ["Nov", "November"], 
          "Dec": ["Dec", "December"]}
targets = days | months

fields = ["filename", "location", "slide", "line", "content"]

def getFiles(target = None):
    files = []
    if (len(sys.argv) > 1):
        target = " ".join(sys.argv[1:])
    
    with open("utils/make-scripts/allMaterials.json", newline="") as jsonFile:
        allMaterials = json.load(jsonFile)
        for material in allMaterials:
            if (target is not None and target == material["path"] + material["file"]):
                files = [target]
                break

            if (target is None or
                target in material["path"] or
                (target == material["file"] and material["path"] == "./")
            ):
                files.append(material["path"] + material["file"])

    return files

def checkDates(target = None):
    dates = {}

    files = getFiles(target)

    for file in files:
        if (file.endswith(".pptx")):
            with open(file.replace(".pptx", ".json"), newline="") as f:
                slides = json.load(f)
                                
                for slide in slides:
                    for text in slide["text"].values():
                        lines = text["content"].split("\n")
                        for line in lines:
                            words = line.split()
                            for word in words:
                                for target in targets.values():
                                    if (word in target):
                                        date = setDate(file, line, slide=slide["slide"])
                                        dates.setdefault(date["filename"], []).append(date)
        elif (file.endswith(".md")):
            with open(file, newline="") as f:
                lines = f.read()
                for i, line in enumerate(lines.split("\n")):
                    words = line.split()
                    for word in words:
                        for target in targets.values():
                            if (word in target):
                                date = setDate(file, line, line=i)
                                dates.setdefault(date["filename"], []).append(date)          

    if not os.path.exists("utils/checkDates/dates-csv/"):
        os.mkdir("utils/checkDates/dates-csv/")

    for key in dates:
        fileName = key.replace(" ", "_").replace(".pptx", ".csv").replace(".md", ".csv")
        with open("utils/checkDates/dates-csv/" + fileName, 'w') as csvfile:
            writer = csv.DictWriter(csvfile, fieldnames=fields)
            writer.writeheader()
            writer.writerows(dates[key])

def setDate(file, content, slide="", line=""):
    date = {}
    date["filename"] = file.split("/")[-1]
    date["location"] = file
    date["slide"] = slide
    date["line"] = line
    date["content"] = content
    return date

if __name__ == "__main__":
    checkDates()