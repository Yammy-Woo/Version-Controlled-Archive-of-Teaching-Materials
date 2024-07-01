import subprocess
from getInputs import getInputs
from validImgPath import validImgPath

def nb2slides():
    inputs, destination = getInputs(nb=True)

    for input in inputs:
        destination = "/".join(input.split("/")[:-1]).strip("/") + "/" if destination == "" else destination
        output = input.split("/")[-1].replace(".ipynb", ".html")
    
        subprocess.run(["jupyter", "nbconvert", "--to", "slides", input, "--output", output, "--output-dir", destination])

        validImgPath(destination + output + ".slides.html")

        print("Downloaded", output.split("/")[-1])

if __name__ == "__main__":
    nb2slides()