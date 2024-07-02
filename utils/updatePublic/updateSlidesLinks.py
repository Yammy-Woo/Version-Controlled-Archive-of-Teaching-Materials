import json
import re
import os
from pptx import Presentation
from pptxtopdf import convert

def updateSlidesLinks(publicRepo, publicLink, file, newFile):
    with open("utils/make-scripts/allMaterials.json", encoding="utf8") as f:
        allMaterials = json.load(f)

        updated = False
        publicLink = publicLink.rstrip(".git") + "/-/tree/main/"

    try:
        prs = Presentation(file)

        for slide in prs.slides:
            for shape in slide.shapes:
                if shape.has_text_frame:
                    for paragraph in shape.text_frame.paragraphs:
                        for run in paragraph.runs:
                            if (run.hyperlink.address and re.search(r"https://(docs|drive).google.com/.*", run.hyperlink.address)):
                                docId = getId(run.hyperlink.address)
                                if docId is None: continue

                                for material in allMaterials:
                                    if (material["id"] == docId):
                                        if "public" in material and publicRepo in material["public"]:
                                            run.hyperlink.address = publicLink + material["public"][publicRepo]
                                            updated = True
                                            break
                if shape.has_table:
                    for row in shape.table.rows:
                        for cell in row.cells:
                            for paragraph in cell.text_frame.paragraphs:
                                for run in paragraph.runs:
                                    if (run.hyperlink.address and re.search(r"https://(docs|drive).google.com/.*", run.hyperlink.address)):
                                        docId = getId(run.hyperlink.address)
                                        if docId is None: continue

                                        for material in allMaterials:
                                            if (material["id"] == docId):
                                                if "public" in material and publicRepo in material["public"]:
                                                    run.hyperlink.address = publicLink + material["public"][publicRepo]
                                                    updated = True
                                                    break
        if updated:
            prs.save(newFile)
            print("Updated links in", newFile)
                      
    except:
        print("Failed to update links in", file)

    # Download PDF
    try:
        # Remove previous PDF
        if os.path.exists(newFile.replace(".pptx", ".pdf")):
            os.remove(newFile.replace(".pptx", ".pdf"))
        
        convert(newFile, "/".join(newFile.split("/")[:-1]))
    except Exception as e:
        print("Failed to download PDF version of", newFile)
        print(e)
    
def getId(url):
    temp = url.split("/")
    if ("e" in temp):
        return temp[6]
    elif (len(temp) >= 8):
        return temp[7]
    elif (len(temp) >= 6):
        return temp[5]
    elif (len(url.split("=")) >= 2):
        return url.split("=")[1].replace("&usp", "")
    return None

if __name__ == "__main__":
    updateSlidesLinks()