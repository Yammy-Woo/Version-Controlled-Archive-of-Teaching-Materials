import urllib.request 
import re
import os

def findImages(file):
    try:
        with open(file, newline="") as f:
            lines = f.read()
            fileName = file.split("/")[-1].split(".")[0].replace(" ", "_")
            path = f"images/{fileName}/"
            if not os.path.exists(path): os.mkdir(path)

            for i, image in enumerate(re.findall(r'!\[.*\]\(.*\)', lines)):
                url = image.split(")")[0].split("(")[1].split()[0]
                imgName = f"{"../" * (len(file.split("/")) - 1)}{path}{i + 1}.png"
                downloadImages(url, imgName)
                lines = lines.replace(url, imgName)
            
            with open(file, "w") as f:
                f.write(lines)
    except: 
        print("Failed to download image.")

def downloadImages(url, name):
    urllib.request.urlretrieve(url, name) 

if __name__ == "__main__":
    findImages()
