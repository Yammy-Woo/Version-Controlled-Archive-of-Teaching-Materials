# Modified from https://developers.google.com/slides/api/quickstart/python
import os
import os.path
import io
import sys
import json
import shutil

from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
from googleapiclient.http import MediaIoBaseDownload

sys.path.insert(1, 'utils/setCreds')
from setCreds import setCreds

PATH = "src/slides/"

def main():
    if len(sys.argv) >= 4 and sys.argv[3] == "update":
        update = True
        with open("utils/getSlides/scripts/slides.json") as jsonfile:
            files = json.load(jsonfile)
            if sys.argv[2] != "":
                ids = []
                for file in files:
                    if sys.argv[2].strip("/") + "/" == file["path"]:
                        ids = [file["id"]]
                        destination = "/".join(file["path"].strip("/").split("/")[:-1]) + "/"
                        break
                    elif sys.argv[2] in file["path"]:
                        ids.append(file["id"])
                        destination = sys.argv[2].strip("/") + "/"
            else:
                ids = [file["id"] for file in files]
                destinations = ["/".join(file["path"].strip("/").split("/")[:-1]) + "/" for file in files]

    else:
        update = False
        if len(sys.argv) >= 2 and sys.argv[1] != "":
            links = [link.strip() for link in sys.argv[1].split(",")]
            ids = getIds(links)
        else:
            with open("utils/getSlides/slides-links.txt", newline="") as f:
                links = f.readlines()
                ids = getIds(links)

        if len(sys.argv) >= 3 and sys.argv[2] != "":
            destination = sys.argv[2].strip("/") + "/"
        else:
            destination = PATH

    # Set credentials
    creds = setCreds()

    try:
        with open("utils/getSlides/scripts/slides.json") as jsonfile:
            slides = json.load(jsonfile)
    except FileNotFoundError:
        slides = []

    for i, id in enumerate(ids):
        if (update and sys.argv[2] == ""):
            destination = destinations[i]
        
        if (not os.path.exists(destination)):
            os.mkdir(destination)
        
        # GET Google slides content
        presentation = getSlides(id, creds)

        if (presentation is not None):
            fileName = validFileName(presentation["title"])

            if not os.path.exists(destination + fileName):
                os.makedirs(destination + fileName)

            # Download Google Slides as pptx
            downloadSlides(id, fileName, creds, destination)
            # Download Google Slides text content as json
            downloadSlidesJson(presentation, destination)

            flag = True
            for slide in slides:
                if (f'{destination}{fileName}/{fileName}.pptx' == slide["path"] + slide["file"] or
                    f'{destination}{fileName}.pptx' == slide["path"] + slide["file"]):
                    flag = False
                    break
            
            if flag:
                slides.append({
                    "id": id,
                    "name": presentation["title"],
                    "file": f'{fileName}.pptx',
                    "path": f'{destination}{fileName}/'
                })

    with open("utils/getSlides/scripts/slides.json", "w") as jsonfile:
        json.dump(slides, jsonfile, indent=4)

def validFileName(fileName):
    reservedChars = ['\\', '/', ':', '*', '?', '\"', '<', '>', '|']
    for char in reservedChars:
        fileName = fileName.replace(char, "")

    return fileName.replace(" ", "_")

def getIds(links):
    ids = []
    for link in links:
        if (link.count("/") == 0):
            ids.append(link.strip())
        elif (len(link.split("/")) >= 6):
            ids.append(link.split("/")[5])
        elif (len(link.split("=")) >= 2):
            ids.append(link.split("=")[1].replace("&usp", ""))
    return ids

def getSlides(id, creds):
    presentation = None
    try:
        service = build("slides", "v1", credentials=creds)
        presentation = (
            service.presentations().get(presentationId=id).execute()
        )
    
    except HttpError as err:
        print(err)
    except TimeoutError as err:
        print(err)
    
    return presentation

def downloadSlidesJson(presentation, destination):
    fileName = validFileName(presentation["title"])
    
    content = []
    slides = presentation.get("slides")
    
    for i, slide in enumerate(slides):
        textContent = {}
        for element in slide["pageElements"]:
            textContent[element["objectId"]] = { "content": "", "links": {} }
            if ("shape" in element and "text" in element["shape"]):
                for text in element["shape"]["text"]["textElements"]:
                    if ("textRun" in text):
                        textContent[element["objectId"]]["content"] += text["textRun"]["content"]
                        if ("style" in text["textRun"] and "link" in text["textRun"]["style"]):
                            textContent[element["objectId"]]["links"][text["textRun"]["style"]["link"]["url"]] = {
                                "startIndex": text["startIndex"] if "startIndex" in text else 0, 
                                "endIndex": text["endIndex"] }

            if ("elementGroup" in element):
                for child in element["elementGroup"]["children"]:
                    if ("shape" in child and "text" in child["shape"]):
                        for text in child["shape"]["text"]["textElements"]:
                            if ("textRun" in text):
                                textContent[element["objectId"]]["content"] += text["textRun"]["content"]
                                if ("style" in text["textRun"] and "link" in text["textRun"]["style"]):
                                    textContent[element["objectId"]]["links"][text["textRun"]["style"]["link"]["url"]] = {
                                        "startIndex": text["startIndex"] if "startIndex" in text else 0, 
                                        "endIndex": text["endIndex"] }

            if ("table" in element):
                for row in element["table"]["tableRows"]:
                    for cell in row["tableCells"]:
                        if "text" in cell:
                            for text in cell["text"]["textElements"]:
                                if ("textRun" in text):
                                    textContent[element["objectId"]]["content"] += text["textRun"]["content"]
                                    if ("style" in text["textRun"] and "link" in text["textRun"]["style"]):
                                        textContent[element["objectId"]]["links"][text["textRun"]["style"]["link"]["url"]] = {
                                            "startIndex": text["startIndex"] if "startIndex" in text else 0, 
                                            "endIndex": text["endIndex"] }

        if len(textContent) < 1: textContent = None

        content.append({
            "slide": i + 1,
            "text": textContent,
        })

    with open(f'{destination}{fileName}/{fileName}.json', 'w') as jsonfile:
        jsonfile.write(
            "[" +
            ",\n".join(json.dumps(i) for i in content) +
            "]\n"
        )

def downloadSlides(id, title, creds, destination):
    try:
        service = build("drive", "v3", credentials=creds)

        file_id = id

        request = service.files().export(fileId=file_id, mimeType="application/vnd.openxmlformats-officedocument.presentationml.presentation")
        file = io.BytesIO()
        downloader = MediaIoBaseDownload(file, request)
        done = False
        while done is False:
            _, done = downloader.next_chunk()
        print(f"Downloaded", title)
        
        file.seek(0)
        with open(f'{destination}{title}/{title}.pptx', "wb") as f:
            shutil.copyfileobj(file, f, length=131072)

    except HttpError as error:
        print(f"An error occurred: {error}")
        file = None
    except ConnectionRefusedError as error:
        print(f"An error occurred: {error}")
        file = None

if __name__ == "__main__":
  main()