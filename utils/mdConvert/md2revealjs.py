import subprocess
from getInputs import getInputs
from validImgPath import validImgPath

def md2revealjs():
    inputs, destination = getInputs()

    for input in inputs:
        output = destination + (input if destination == "" else input.split("/")[-1]).replace(".md", ".html")
        subprocess.run(["pandoc", "-f", "markdown", "-t", "revealjs", 
                        input, "-s", "-o", output, 
                        "-V", "revealjs-url=https://unpkg.com/reveal.js/", 
                        "--slide-level=3"])

        validImgPath(output)
        print("Downloaded", output.split("/")[-1])
            

if __name__ == "__main__":
    md2revealjs()
