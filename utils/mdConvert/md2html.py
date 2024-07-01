import subprocess
from getInputs import getInputs
from validImgPath import validImgPath

def md2html(pdf = False):
    inputs, destination = getInputs()
    outputs = []
    warnings = ""

    for input in inputs:
        output = destination + (input if destination == "" else input.split("/")[-1]).replace(".md", ".html")
        outputs.append(output)

        subprocess.run(["pandoc", "-f", "markdown", "-t", "html5", input, "-o" , output])

        warning = validImgPath(output, "../" * (len(destination.split("/")) - 1))

        if not pdf:
            print("Downloaded", output.split("/")[-1])
        else:
            warning = warning.replace(output, output.replace(".html", ".pdf"))
        warnings += warning
    
    if not pdf:
        print("\n---------------------------------------\n" + warnings + "\n---------------------------------------\n")
        print('Please ensure to copy the images from the "images" directory and update their paths accordingly when moving the HTML files.')
    
    return outputs, warnings

if __name__ == "__main__":
    md2html()