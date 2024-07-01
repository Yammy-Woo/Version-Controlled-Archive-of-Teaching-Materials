import json
import re
from pptx import Presentation
import aspose.slides as slides

def updateSlidesLinks(publicRepo, publicLink, file, newFile):
    with open("utils/make-scripts/allMaterials.json") as f:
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
                                docId = None
                                temp = run.hyperlink.address.split("/")
                                if ("e" in temp):
                                    docId = temp[6]
                                elif (len(temp) >= 8):
                                    docId = temp[7]
                                elif (len(temp) >= 6):
                                    docId = temp[5]
                                elif (len(run.hyperlink.address.split("=")) >= 2):
                                    docId = run.hyperlink.address.split("=")[1].replace("&usp", "")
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
    # try:
    #     with slides.Presentation(newFile) as presentation:
    #         presentation.save(newFile.replace(".pptx", ".pdf"), slides.export.SaveFormat.PDF)
    # except:
    #     print("Failed to download PDF version of", newFile)
    
if __name__ == "__main__":
    updateSlidesLinks()