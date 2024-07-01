# Modified from https://developers.google.com/slides/api/quickstart/python
import os
import os.path
import sys
import io
import shutil
import json

from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
from googleapiclient.http import MediaIoBaseDownload
from downloadImages import findImages

sys.path.insert(1, 'utils/setCreds')
from setCreds import setCreds

SCOPES = ['https://www.googleapis.com/auth/drive']
force = True if len(sys.argv) >= 3 and sys.argv[2] == "force" else False

def main():
    if len(sys.argv) >= 2 and sys.argv[1] != "":
        url = sys.argv[1]
    else:
        with open("utils/updateDrive/link.txt") as f:
            url = f.readline()

    driveId = getId(url).strip()
    print("Google Drive ID:", driveId)

    # Set credentials
    creds = setCreds()

    with open("utils/make-scripts/allMaterials.json", newline="") as f:
        try:
            allMaterials = json.load(f)
        except:
            allMaterials = []
    
        docs = checkModifiedTime(getContent(driveId, creds, "document"), allMaterials)
        slides = checkModifiedTime(getContent(driveId, creds, "presentation"), allMaterials)
        spreadsheets = checkModifiedTime(getContent(driveId, creds, "spreadsheet"), allMaterials)
        files = checkModifiedTime(getContent(driveId, creds), allMaterials)

        print(f"Updating {len(docs)} Google Documents:")
        print(docs)
        print()

        with open("utils/docs-to-md/docs-links.txt", "w") as f:
            content = "\n".join([doc["id"] for doc in docs])
            f.write(content)
            f.close()

        print(f"Updating {len(slides)} Google Slides:")
        print(slides)
        print()

        with open("utils/getSlides/slides-links.txt", "w") as f:
            content = "\n".join([slide["id"] for slide in slides])
            f.write(content)
            f.close()
        
        print(f"Updating {len(spreadsheets)} Google Sheets:")
        print(spreadsheets)
        print()

        for spreadsheet in spreadsheets:
            spreadsheet["name"] += ".csv"
            spreadsheet["path"] = downloadSpreadsheet(spreadsheet["id"], spreadsheet["name"], creds)

        for i, file in enumerate(files):
            path = downloadContent(file["id"], file["name"], file["mimeType"], creds)
            if path is None:
                files[i] = None
            else:
                files[i]["path"] = path
        files = [file for file in files if file is not None]

        print(f"Updating {len(files)} other files:")
        print(files)
        print()

        allMaterials = updateMaterials(docs, allMaterials)
        allMaterials = updateMaterials(slides, allMaterials)
        allMaterials = updateMaterials(spreadsheets, allMaterials)
        allMaterials = updateMaterials(files, allMaterials)

        with open("utils/make-scripts/allMaterials.json", "w") as f:
            json.dump(allMaterials, f, indent=4)

    with open("utils/updateDrive/link.txt", "w") as f:
        f.write(driveId)

def getId(url):
    try:
        if len(url.split("/")) == 0:
            return url
        temp = url.split("/")[-1]
        if len(temp.split("=")) >= 3:
            return temp.split("=")[1].replace("&usp", "")
        if len(temp.split("=")) >= 2:
            return temp.split("=")[0].replace("?usp", "")
        return temp
    except:
        print("Invalid Google Drive link format")
        return None

def getContent(driveId, creds, type=None):
    if (type is None):
        mimeType = "".join([" and mimeType != 'application/vnd.google-apps.document'", 
            " and mimeType != 'application/vnd.google-apps.presentation'",
            " and mimeType != 'application/vnd.google-apps.spreadsheet'",
            " and mimeType != 'application/vnd.google-apps.form'"])
    else:
        mimeType = f" and mimeType = 'application/vnd.google-apps.{type}'"

    try:
        service = build("drive", "v3", credentials=creds)
        files = []
        page_token = None

        while True:
            response = (
                service.files()
                .list(
                    q=f"'{driveId}' in parents and mimeType = 'application/vnd.google-apps.folder'",
                    spaces="drive",
                    fields="nextPageToken, files(id, name, mimeType, modifiedTime)",
                    pageToken=page_token,
                )
                .execute()
            )
            
            page_token = response.get("nextPageToken", None)
            if page_token is None:
                break
        
        for folder in response.get("files", []):
            files.extend(getContent(folder["id"], creds, type))

        while True:
            response = (
                service.files()
                .list(
                    q=f"'{driveId}' in parents and mimeType != 'application/vnd.google-apps.folder'" + mimeType,
                    spaces="drive",
                    fields="nextPageToken, files(id, name, mimeType, modifiedTime)",
                    pageToken=page_token,
                )
                .execute()
            )

            files.extend(response.get("files", []))

            page_token = response.get("nextPageToken", None)
            if page_token is None:
                break


    except HttpError as error:
        print(f"An error occurred: {error}")
        files = None

    return files

def checkModifiedTime(files, allMaterials):
    newFiles = []
    if files is None: return []
    for file in files:
        flag = True
        for material in allMaterials:
            if not force and material["id"] == file["id"] and "modifiedTime" in material and material["modifiedTime"] >= file["modifiedTime"]:
                flag = False
                break
            elif (material["name"] == file["name"] and 
                  "mimeType" in material and material["mimeType"] == file["mimeType"] and 
                  "modifiedTime" in material and material["modifiedTime"] >= file["modifiedTime"] and
                   material["id"] != file["id"]):
                flag = False
                break
        if flag: newFiles.append(file)
    return newFiles

def downloadSpreadsheet(id, name, creds):
    if (name.lower() == "resources.csv"):
        path = "resources/"
    else:
        path = "src/spreadsheets/"

    if (not os.path.exists(path)):
        os.mkdir(path)
    
    try:
        service = build("drive", "v3", credentials=creds)

        file_id = id

        request = service.files().export_media(fileId=file_id, mimeType="text/csv")
        file = io.BytesIO()
        downloader = MediaIoBaseDownload(file, request)
        done = False
        while done is False:
            _, done = downloader.next_chunk()
        
        file.seek(0)
       
        with open(f'{path}{name}', "wb") as f:
            shutil.copyfileobj(file, f, length=131072)

    except HttpError as error:
        print(f"An error occurred: {error}")
        file = None

    return f'{path}'

def downloadContent(id, name, mimeType, creds):
    notebook = False
    if (mimeType == "video/mp4"):
        return None

    if (mimeType == "application/vnd.google.colaboratory" or ".ipynb" in name):
        path = "notebooks/"
        notebook = True
    else:
        path = "src/markdown/content/"
    
    if (not os.path.exists(path)):
        os.mkdir(path)

    try:
        service = build("drive", "v3", credentials=creds)

        file_id = id

        request = service.files().get_media(fileId=file_id)
        file = io.BytesIO()
        downloader = MediaIoBaseDownload(file, request)
        done = False
        while done is False:
            _, done = downloader.next_chunk()
        
        file.seek(0)

        fileName = f'{path}{name.replace(" ", "_")}'
        with open(fileName, "wb") as f:
            shutil.copyfileobj(file, f, length=131072)

            if notebook:
                findImages(fileName)

    except HttpError as error:
        print(f"An error occurred: {error}")
        file = None

    return path

def updateMaterials(files, allMaterials):
    for file in files:
        flag = True
        for i, material in enumerate(allMaterials):
            if (file["id"] == material["id"] and file["id"] != "") or ("path" in file and "file" in file and file["path"] + file["file"] == material["path"] + material["file"]):
                allMaterials[i]["id"] = file["id"]
                allMaterials[i]["mimeType"] = file["mimeType"]
                allMaterials[i]["modifiedTime"] = file["modifiedTime"]
                flag = False

        if flag:
            allMaterials.append({
                "id": file["id"],
                "name": file["name"],
                "mimeType": file["mimeType"],
                "file": file["name"].replace(" ", "_") if "path" in file else "",
                "path": file["path"] if "path" in file else "",
                "modifiedTime": file["modifiedTime"]
            })

    return allMaterials

if __name__ == "__main__":
  main()