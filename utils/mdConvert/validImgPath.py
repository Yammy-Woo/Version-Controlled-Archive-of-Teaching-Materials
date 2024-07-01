import re

def validImgPath(output, imgPath):
    warnings = ""
    with open(output, newline="") as rf:
        lines = rf.read()
        lines = re.sub(r'src="(../)*images/', 'src="' + imgPath + 'images/', lines)

        lines = re.sub("<!-- <style>", "<style>", lines)
        lines = re.sub("</style> -->", "</style>", lines)
        lines = lines.replace('<figcaption aria-hidden="true">image</figcaption>', "")
        lines = re.sub("</*figure>", "", lines)

        matches = re.findall(r'(href="\.\.\/+.*")', lines)
        matches = [link for link in matches if "images/" not in link]
        for match in matches:
            fileName = match.split("../")[-1].rstrip(")")
            warnings += f"\nThe file {output} contains a link to {fileName}. Please modify the link if necessary.\n"

        with open(output, "w") as wf:
            wf.write(lines)
    return warnings