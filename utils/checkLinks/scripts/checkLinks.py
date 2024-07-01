import requests
from bs4 import BeautifulSoup
import csv
import json
import sys
import os
import ssl
from http.client import responses
import re
import subprocess

from urllib3.exceptions import InsecureRequestWarning
from urllib3 import disable_warnings

disable_warnings(InsecureRequestWarning)

fields = ["filename", "location", "slide", "line", "type", "content", "title", "status", "reason", "url"]
ssl._create_default_https_context = ssl._create_unverified_context
output = "\n---------------------------------------------"

def getFiles(target = None):
    directory = "utils/checkLinks/links-csv"
    files = []
    
    if (len(sys.argv) > 1):
        target = " ".join(sys.argv[1:])

    if (target == "failed"):
        with open("utils/checkLinks/failed-links.csv", newline="") as f:
            failedLinks = csv.DictReader(f)
            return [file["location"] for file in failedLinks]

    if (target is None or target == ""): 
        for subdir, _, fileNames in os.walk(directory):
            for fileName in fileNames:
                file = os.path.join(subdir, fileName)
                if os.path.isfile(file):
                    files.append(file)
        return files
    
    if os.path.isfile(target):
        fileName = target.split("/")[-1]
        if (fileName.split(".")[-1] == "pptx"):
            file = os.path.join(directory, "slides", fileName.replace(".pptx", ".csv"))
        elif (fileName.split(".")[-1] == "md"):
            file = os.path.join(directory, fileName.replace(".md", ".csv"))
        return [file]

    for subdir, _, fileNames in os.walk(target):
        for fileName in fileNames:
            filepath = os.path.join(subdir, fileName)
            if os.path.isfile(filepath):
                if (fileName.split(".")[-1] == "pptx"):
                    file = os.path.join(directory, "slides", fileName.replace(".pptx", ".csv"))
                elif (fileName.split(".")[-1] == "md"):
                    file = os.path.join(directory, fileName.replace(".md", ".csv"))
                if os.path.isfile(file):
                    files.append(file)
    return files

def checkLinks(files = None):
    files = getFiles(files) 
    fails = []

    checked = {}
    for file in files:
        with open(file, newline="") as csvfile:
            reader = csv.DictReader(csvfile)
            for link in reader:
                # Check if url is already checked before
                if link["url"] in checked:
                    link = checked[link["url"]]
                else:
                    if (link["type"] == "image"):
                        if not os.path.isfile(file):
                            link["reason"] = "Image file not found"
                        else: link["reason"] = ""
                    elif (re.match(r".*@[mail]*dcu.ie", link["url"])):
                        continue
                    elif (re.match(r"(../)*(src|notebooks)/.*", link["url"])):
                        checkPath(link)
                    elif (re.match(r"https://(docs|drive).google.com/.*", link["url"])):
                        checkDocs(link)
                    else:
                        checkStatus(link, True)

                if (link["reason"] != ""):
                    fails.append(link)
                
                checked[link["url"]] = link
        
    with open("utils/checkLinks/failed-links.csv", 'w') as csvfile:
        writer = csv.DictWriter(csvfile, fieldnames=fields)
        writer.writeheader()
        writer.writerows(fails)
    
    if (len(fails) > 0):
        print(output)
        print(len(fails), "possibily failed links found.")
        print("See utils/checkLinks/failed-links.csv for more information of failed links.")

def requestPage(link):
    page = None
    try:
        headers = (
            {
                'User-Agent': 'Mozilla/5.0 (Macintosh; Intel Mac OS X 10_15_7) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/124.0.0.0 Safari/537.36',
            }
        )
        verify="utils/checkLinks/scripts/certifi/certs.pem"
        page = requests.get(link["url"], headers=headers, verify=verify)
    except:
        try:
            page = requests.get(link["url"], headers=headers, verify=False)
        except Exception as e:
            link["reason"] = "Exception occured: " + repr(e)
    return page

def checkStatus(link, checkTitle = False):
    page = requestPage(link)
    if (page is None): return link

    soup = BeautifulSoup(page.text, 'html.parser')
    link["status"] = page.status_code
    link["reason"] = ""

    if (page.status_code != 200):
        link["reason"] = responses[page.status_code] if page.status_code in responses else "Unknown status code"
    elif (checkTitle):
        if (
            (soup.title is not None and soup.title.string is not None and soup.title.string != link["title"]) or
            (link["title"] != "" and soup.title is not None and soup.title.string is None)
        ):
            link["reason"] = "Page title modified from " + link["title"] + " to " + soup.title.string
        elif (link["title"] != "" and soup.title is None):
            link["reason"] = "Page title modified from " + link["title"] + " to None"
    
    if (soup.title and soup.title.string):
        link["title"] = soup.title.string

    return link

def checkDocs(link):
    try:
        temp = link["url"].split("/")
        if ("e" in temp):
            docId = temp[6]
        elif (len(temp) >= 8):
            docId = temp[7]
        elif (len(temp) >= 6):
            docId = temp[5]
        else:
            docId = link["url"].split("=")[1].replace("&usp", "")
    except:
        return checkStatus(link)
    
    with open("utils/make-scripts/allMaterials.json", newline="") as jsonfile:
        try:
            docs = json.load(jsonfile)
        except:
            docs = []
        
        if docId in [doc["id"] for doc in docs]:
            link["status"] = 200
            return
        else:
            try:
                process = subprocess.run(['node', 'callFetch.js', docId], capture_output=True)
                docName = str(process.stdout.rstrip())[2:-1]
                
                for doc in docs:
                    if (docName == doc["name"]):
                        output += f'\n[{link["url"]}] might be an outdated version of {doc["path"] + doc["file"]}\n'
                        break
            except Exception as e:
                print(f"Error: {e}")
    
            return checkStatus(link)

def checkPath(link):
    if os.path.isfile(link["url"].replace("../", "")):
        link["title"] = link["url"].split("/")[-1]
        link["status"] = 200
        link["reason"] = ""
    else:
        link["reason"] = "Local file does not exist"

    return link

if __name__ == "__main__":
    checkLinks()