import subprocess
import os
from md2html import md2html

inputs, warnings = md2html(pdf = True)

for input in inputs:
    temp = input.split("/")
    cwd = "/".join(temp[:-1])
    inp = temp[-1]
    output = inp.replace(".html", ".pdf")

    subprocess.run(["pandoc", inp, "-o", output, "-V", "colorlinks=true"], cwd = cwd)
    os.remove(input)
    print("Downloaded", output.split("/")[-1])

print("\n---------------------------------------\n" + warnings.replace(".html", ".pdf") + "\n---------------------------------------\n")