This is a project I worked on during my third-year internship to streamline the organisation and publishing of teaching materials by automatically retrieving files from Google Drive and managing them in a Git repository. The system reduced manual work by allowing users to generate a version-controlled archive using simple Makefile commands. It also included tools for file processing, such as format conversion, broken link detection, and keyword search. I integrated Google APIs to access documents and used GitHub pipelines to automate the build and publishing process, improving efficiency and reliability.
  
<a id="h.8z640jflh6ym" name="h.8z640jflh6ym"></a>

2023\-ca273\-materials
==============

<a id="h.ls6t31x1dy9h" name="h.ls6t31x1dy9h"></a>

# Content

<!---->
- **[Content](#h.ls6t31x1dy9h)**
- **[Repository Structure](#h.uy7vdmh1si6d)**
- **[Installation](#h.e5qk442cm80v)**
   - **[Setting Up Credentials for Google APIs](#h.m5pbvx9uhlk1)**
- **[Utils](#h.d5i951a64raq)**
   - **[Download all files in a Google Drive folder](#h.sz5ugmym6hek)**
      - **[How to Use](#h.hl49xypk3hfv)**
      - **[File Organization](#h.bol79hudjm2)**
   - **[Upload files to a public repository](#h.lr9p5wa6s0pu)**
      - **[How to Use](#h.h2yjop9p57d)**
   - **[Google Document to Markdown Conversion](#h.you7bc6z5qbk)**
      - **[How to Use](#h.m4piihan84sv)**
      - **[Updating Existing Documents](#h.98p5vsmq8mk4)**
      - **[Important note](#h.flymv27vu9l2)**
   - **[Version Control of Google Slides](#h.spmahtpcp1e9)**
      - **[How to Use](#h.2xbyudw1c5vd)**
      - **[Updating Existing Slides](#h.z754zwu4ijua)**
   - **[Check Broken Links and Images](#h.66qlmjynjkgk)**
      - **[How to Use](#h.lyluadqirtlj)**
      - **[Important note](#h.jbfjfwm41qsb)**
   - **[Search for Dates in Slides](#h.8szjzq9u8uz5)**
      - **[How to Use](#h.m34qilk6ep45)**
   - **[Convert Markdown to PDF](#h.vsym4nsqbvxj)**
      - **[How to Use](#h.oz3ijmfvrajo)**
   - **[Convert Markdown to HTML](#h.ittvkbrlpp3e)**
      - **[How to Use](#h.24gjtj68kvwq)**
   - **[Search for Keywords](#h.d3wj7rf9abtf)**
      - **[How to Use](#h.mk0op98jyysv)**
      - **[Important note](#h.i4oajfuwzjy6)**
- **[Caution](#h.4mn1b54sui0n)**
- **[Requirements](#h.nzjcs9n8poqv)**

<a id="h.uy7vdmh1si6d" name="h.uy7vdmh1si6d"></a>

# Repository Structure

<span style="font-size:12pt;">datasets :</span> toy ones only, .md files with links and info to larger public datasets

images : images downloaded from documents

notebooks : .ipynb files

<!---->
- exercises/

- examples<span style="font-size:12pt;">/
</span>

- <span style="font-size:12pt;">solutions/
</span>

public : public repositories

<span style="font-size:12pt;">src
</span>

<!---->
- <span style="font-size:12pt;">figures : include ppt & ipynb ? outputs are saved to ../../images/
</span>

- <span style="font-size:12pt;">markdown
</span>

   - <span style="font-size:12pt;">content : other documents \(e.g. md, html, tex, pdf\)
</span>

   - <span style="font-size:12pt;">assignments
</span>

- <span style="font-size:12pt;">quiz : </span><span style="font-size:12pt;">[moodle format ?](https://docs.moodle.org/39/en/GIFT_format)</span>
- <span style="font-size:12pt;">slides
</span>

- spreadsheets

<span style="font-size:12pt;">resources : csv of resources \(urls,title,reason,used in document\)
</span>

<span style="font-size:12pt;">utils
</span>

- checkDates : scripts to find all dates in slides

   - dates\-csv: csv files of information of dates in each document

- checkLinks : <span style="font-size:12pt;">scripts to check for broken links and </span>missing images

   - links\-csv/ : csv files of information of links and images in each document

   - scripts/

   - failed\-links.csv : a list of found failed links

- docs\-to\-md : scripts to convert Google Documents to markdown files

   - scripts/

   - docs\-links.txt : a text file for user to input Google Document links

- getSlides : scripts to download Google Slides and keep track of their text contents

   - scripts/

   - slides\-links.txt : a text file for user to input Google Slides links

- make\-scripts : other scripts to support makefile operations

- mdconvert : scripts to convert Markdown files to other formats \(pdf, html, reveal.js\)

- setCreds : scripts to set Google API credentials

- trainingData : scripts to generate AI training data from teaching materials

- updateDrive : scripts to download all files in a given Google Drive folder

- updatePublic : scripts to upload selected files to the public repository

- scratchpad.md : reference of frequently used commands and options

<a id="h.e5qk442cm80v" name="h.e5qk442cm80v"></a>

# Installation

<!---->
1. See the **[Requirements](#h.nzjcs9n8poqv)** section for the necessary tools and dependencies for your system.

2. Git clone the repository and cd to the repository directory.

3. Run&nbsp;`make build`&nbsp;to install all required packages.

<a id="h.m5pbvx9uhlk1" name="h.m5pbvx9uhlk1"></a>

# Setting Up Credentials for Google APIs

This project uses the following Google APIs:

<!---->
- Google Docs API v1

- Google Slides API v1

- Google Drive API v3

While the credentials are **pre\-configured** in the project, you can set up your own credentials by following these steps:

<!---->
1. Sign in or create a [Google Cloud account](https://console.cloud.google.com/)

2. Follow the instructions on [Setting up OAuth 2.0](https://support.google.com/cloud/answer/6158849?hl=en) to set up a Desktop type OAuth 2.0 client ID.

![image](images/README/1.png)

   1. To access the client secret, click on the name of the OAuth 2.0 client ID.

   &nbsp;&nbsp;&nbsp;![image](images/README/2.png)

3. Follow the instructions on [Enable and disable APIs \- API Console Help](https://support.google.com/googleapi/answer/6158841?hl=en) to enable the following APIs: 

   1. Google Drive API

   2. Google Docs API

   3. Google Slides API.

4. Download the desktop OAuth client JSON file by clicking the rightmost button.

![image](images/README/3.png)

<!---->
- Rename the file to credentials.json. 

- Place the file in [utils/setCreds/](https://gitlab.computing.dcu.ie/wooh2/2023-ca273-materials/-/tree/main/utils/setCreds/).

<a id="h.d5i951a64raq" name="h.d5i951a64raq"></a>

# Utils

See [scratchpad.md](utils/scratchpad.md) for all frequently used commands and options.

<a id="h.sz5ugmym6hek" name="h.sz5ugmym6hek"></a>

## Download all files in a Google Drive folder

<a id="h.hl49xypk3hfv" name="h.hl49xypk3hfv"></a>

### How to Use

To download all files from a Google Drive folder, run the following command:

`make downloadDrive LINK=<link>`&nbsp;

To update only modified files from a Google Drive folder, run the following command:

`make updateDrive LINK=<link>`&nbsp;

Replace&nbsp;`<link>`&nbsp;with the actual link to the Google Drive folder you want to download from.

<a id="h.bol79hudjm2" name="h.bol79hudjm2"></a>

### File Organization

The downloaded files will be organised into the following structure:

Google Documents:

<!---->
- Google Documents will be converted and downloaded as Markdown files

- Files with names containing “Exercise” will be located in notebooks/exercises

- Files with names containing “A\{0\-9\}” will be located in src/markdown/assignments

- Other files will be located in src/markdown/content

Google Slides:

<!---->
- Google Slides will be downloaded as .pptx files and located in src/slides/ in a folder named after the .pptx file

Google Sheets:

<!---->
- Google Sheets will be downloaded as .csv files and located in src/spreadsheets/

Notebooks:

<!---->
- Notebooks \(.ipynb files\) will be downloaded and located in notebooks/exercises

Other Files:

<!---->
- Other file types \(e.g., PDFs\) will be located in src/markdown/content

Excluded Files:

<!---->
- Other Google Workspace document types \(e.g. Google Forms\) will not be downloaded

- Videos will not be downloaded

<a id="h.73co6es912oo" name="h.73co6es912oo"></a>

### Important note

<!---->
- If the update fails midway, you can bypass the previous steps and proceed directly with the following commands:

   - To download the Google Slides:&nbsp;`make getSlides`&nbsp;
   - To download the Google Documents:&nbsp;`make docs2md`&nbsp;

<a id="h.lr9p5wa6s0pu" name="h.lr9p5wa6s0pu"></a>

## Upload files to a public repository

<a id="h.h2yjop9p57d" name="h.h2yjop9p57d"></a>

### How to Use

There are two options for uploading files to the public repository:

<!---->
1. Using&nbsp;`public.json`&nbsp;
   1. Specify the files in each folder within [`public/public.json`](https://gitlab.computing.dcu.ie/wooh2/2023-ca273-materials/-/blob/main/public/public.json)

   &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;Example:

   &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;![image](images/README/4.png)

   2. To upload selected folder to the public repository, run the command:

   &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`make updatePublic TARGET=<target> LINK=<link> DEST=<destination>`&nbsp;

<!---->
- `<target>`&nbsp;\(optional\): Specifies the name of the folder you want to upload \(e.g.&nbsp;`“Week1”`,&nbsp;`“Week2”`&nbsp;in the example above\). If not provided, it defaults to uploading all folders specified in&nbsp;`public.json`.

- `<link>`&nbsp;\(optional\): Specifies the URL of the public repository. Use this parameter only when you are adding a new public repository.

- `<destination>`&nbsp;\(optional\): Specifies the relative path of the public repository within the repository. This is useful when there are multiple repositories to distinguish between them. If not provided, it defaults to the first repository in the&nbsp;`public/`&nbsp;directory.

<!---->
1. Manually managing files

   1. Create folders and add files as needed in the public repository.

   2. To commit the changes in the public repository, run the command:

   &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`make publishPublic TARGET=<target> DEST=<destination>`

<!---->
- `<target>`&nbsp;\(optional\): Specifies the name of the folder you want to upload \(e.g.&nbsp;`“Week1”`,&nbsp;`“Week2”`&nbsp;in the example above\). If not provided, it defaults to uploading all folders specified in&nbsp;`public.json`.

- `<link>`&nbsp;\(optional\): Specifies the URL of the public repository. Use this parameter only when you are adding a new public repository.

- `<destination>`&nbsp;\(optional\): Specifies the relative path of the public repository within the repository. This is useful when there are multiple repositories to distinguish between them. If not provided, it defaults to the first repository in the&nbsp;`public/`&nbsp;directory.

<a id="h.dpid0smajrlf" name="h.dpid0smajrlf"></a>

### Important note

<!---->
- Do not manually delete the folder of the public repository. 

   &nbsp;&nbsp;&nbsp;To remove a public repository, use the command: 

   &nbsp;&nbsp;&nbsp;`make removePublic TARGET=public/<published-materials>`

- If you encounter the error:

   &nbsp;&nbsp;&nbsp;`fatal: in unpopulated submodule 'public/<published-materials>'`&nbsp;&nbsp;

   &nbsp;&nbsp;&nbsp;Run the following command to remove the submodule: 

   &nbsp;&nbsp;&nbsp;`make removePublic TARGET=public/<published-materials>`&nbsp;

   &nbsp;&nbsp;&nbsp;Then, add the submodule again with:

   &nbsp;&nbsp;&nbsp;`make updatePublic LINK=<link>`.

<a id="h.you7bc6z5qbk" name="h.you7bc6z5qbk"></a>

## Google Document to Markdown Conversion

<a id="h.m4piihan84sv" name="h.m4piihan84sv"></a>

### How to Use

There are two ways to input Google Document links

<!---->
1. Insert by text file

   1. Add the URLs of the Google Documents to utils/docs\-to\-md/docs\-links.txt

   &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;![image](images/README/5.png)

   2. Run the command: 

   &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`make docs2md`&nbsp;

   3. The converted Markdown files will be organised according to the structure outlined in the **[File Organization](#h.bol79hudjm2)** section.

2. Insert by Command Line

   1. Run the command: 

   &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`make docs2md LINK=<link> DEST=<destination>` 

<!---->
- `<link>`&nbsp;: Specifies the link\(s\) of the Google document. If multiple links are provided, separate them by a comma \(,\).

- `<destination>`&nbsp;\(optional\): Specifies the directory where the converted Markdown files will be located. If not provided, the converted markdown files will be organised according to the structure outlined in the **[File Organization](#h.bol79hudjm2)** section.

<a id="h.98p5vsmq8mk4" name="h.98p5vsmq8mk4"></a>

### Updating Existing Documents

To update existing documents, run the command: 

`make updateDocs TARGET=<target>`

<!---->
- `<target>`&nbsp;\(optional\): Specifies the path to the file or directory you want to update. 

- If a directory is specified, all Google Documents within the directory will be updated to the latest version. If not provided, all Google Documents within the repository will be updated.

<a id="h.flymv27vu9l2" name="h.flymv27vu9l2"></a>

### Important note

<!---->
- After updating the documents, committing the changes and performing a git push is necessary for the image paths to function correctly. This is because the paths are GitLab links and require the images to be uploaded to GitLab.

- Bullet lists can easily contain errors. Ensure they are carefully reviewed before publishing.

<a id="h.spmahtpcp1e9" name="h.spmahtpcp1e9"></a>

## Version Control of Google Slides

<a id="h.2xbyudw1c5vd" name="h.2xbyudw1c5vd"></a>

### How to Use

There are two ways to input Google Slides links

<!---->
1. Insert by text file

   1. Add the URLs of the Google Slides to utils/getSlides/slides\-links.txt

   &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;![image](images/README/6.png)

   2. Run the command: 

   &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`make getSlides`&nbsp;

   3. The downloaded slides will be located in src/slides.

2. Insert by Command Line

   1. Run the command: 

   &nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;&nbsp;`make getSlides LINK=<link> DEST=<destination>` 

      1. `<link>`&nbsp;: Specifies the link\(s\) of the Google Slides. If multiple links are provided, separate them by a comma \(,\). 

      2. `<destination>`&nbsp;\(optional\): Specifies the directory where the slides will be located. If not provided, the downloaded slides will be located in src/slides.

A directory will be created with a name corresponding to the slides, containing the slides downloaded as a .pptx file. 

<!---->
- Example: if the Google slides is named Slide1, it will be stored as Slide1/Slide1.pptx.

Additionally, within the directory, a JSON file will store the list of text contents and links for each slide. This information will be used for keyword searching and content updates.

<a id="h.z754zwu4ijua" name="h.z754zwu4ijua"></a>

### Updating Existing Slides

To update existing documents, run the command: 

`make updateSlides TARGET=<target>`

<!---->
- `<target>`&nbsp;\(optional\): Specifies the directory or file to be updated. If not provided, all Google Slides within the repository will be updated. 

- If a directory is specified, all Google Slides within the directory will be updated to the latest version. 

<a id="h.66qlmjynjkgk" name="h.66qlmjynjkgk"></a>

## Check Broken Links and Images

<a id="h.lyluadqirtlj" name="h.lyluadqirtlj"></a>

### How to Use

To search and check links in Markdown files and update their information, run the command: 

`make updateLinks TARGET=<target>`

To check if previously updated links are broken, run the command: 

`make checkLinks TARGET=<target>`

<!---->
- `<target>`&nbsp;\(optional\):  Specifies the directory or file to be checked. If not provided, the action will apply to all directories used to store markdown files and slides, including:

   - notebooks/exercises

   - src/markdown

   - src/slides

- The information of failed links will be stored in `failed-links.csv`. 

- The information of all links in each document will be stored in a CSV file, named after the document, and located in utils/checkLinks/links\-csv.

<a id="h.jbfjfwm41qsb" name="h.jbfjfwm41qsb"></a>

### Important note 

<!---->
- For links, the checking will be based on the response status of the page and whether the title of the page has been modified since the last update.

- For images, the checking will verify if the image is downloaded and stored within the repository.

<a id="h.8szjzq9u8uz5" name="h.8szjzq9u8uz5"></a>

## Search for Dates

<a id="h.m34qilk6ep45" name="h.m34qilk6ep45"></a>

### How to Use

To search for dates in slides, run the command: 

`make checkDates TARGET=<target>`

<!---->
- `<target>`&nbsp;\(optional\): Specifies the directory or file to be searched. If not provided, the action will apply to all converted Markdown files within the repository.
- The information of all dates in each document will be stored in a CSV file, named after the document, and located in utils/updateDates/dates\-csv.

<a id="h.vsym4nsqbvxj" name="h.vsym4nsqbvxj"></a>

## Convert Markdown to PDF

<a id="h.oz3ijmfvrajo" name="h.oz3ijmfvrajo"></a>

### How to Use

To convert Markdown files to PDFs, run the command: 

`make md2pdf TARGET=<target> DEST=<destination>`

<!---->
- `<target>`&nbsp;\(optional\): Specifies the directory or file to be converted. If not provided, the action will apply to all converted Markdown files within the repository.

- `<destination>`&nbsp;\(optional\): Specifies the directory or file where the converted PDFs will be placed. If not provided, the PDFs will be placed in the same directory as the original Markdown files.

<a id="h.ittvkbrlpp3e" name="h.ittvkbrlpp3e"></a>

## Convert Markdown to HTML

<a id="h.24gjtj68kvwq" name="h.24gjtj68kvwq"></a>

### How to Use

To convert Markdown files to HTMLs, run the command: 

`make md2html TARGET=<target> DEST=<destination>`

- `<target>`&nbsp;\(optional\): Specifies the directory or file to be converted. If not provided, the action will apply to all converted Markdown files within the repository.
- `<destination>`&nbsp;\(optional\): Specifies the directory or file where the converted HTML files will be placed. If not provided, the HTML files will be placed in the same directory as the original Markdown files.

<a id="h.eckksn44vy81" name="h.eckksn44vy81"></a>

## Convert Markdown to Reveal.js

<a id="h.219ceye152ii" name="h.219ceye152ii"></a>

### How to Use

To convert Markdown files to Reveal.js files, run the command:

`make md2revealjs TARGET=<target> DEST=<destination>`&nbsp;

<!---->
- Convert Markdown files to reveal.js files

- `<target>`&nbsp;\(optional\): Specifies the directory of files or file to convert. If not provided, all Markdown files within the repository will be converted.

- `<destination>`&nbsp;\(optional\): Specifies the directory or file where the converted reveal.js files will be placed. If not provided, the reveal.js files will be placed in the same directory as the original Markdown files.

<a id="h.kttnrfo3tozu" name="h.kttnrfo3tozu"></a>

## Convert Jupyter Notebooks to Reveal.js

<a id="h.82691wxilj91" name="h.82691wxilj91"></a>

### How to Use

To convert Jupyter Notebooks files to Reveal.js files, run the command:

`make nb2slides TARGET=<target> DEST=<destination>`&nbsp;

<!---->
- Convert Jupyter Notebooks files to reveal.js files

- `<target>`&nbsp;\(optional\): Specifies the directory of files or file to convert. If not provided, all .ipynb files within the repository will be converted.

- `<destination>`&nbsp;\(optional\): Specifies the directory or file where the converted reveal.js files will be placed. If not provided, the reveal.js files will be placed in the same directory as the original Markdown files.

<a id="h.d3wj7rf9abtf" name="h.d3wj7rf9abtf"></a>

## Search for Keywords

<a id="h.mk0op98jyysv" name="h.mk0op98jyysv"></a>

### How to Use

To search for keywords, follow the following steps:

<!---->
1. Run the command:&nbsp;`make search`

2. Enter the keyword and press Enter

3. Press Enter without typing any character to quit the search

The search includes all markdown files, slides and .ipynb files within the following directories:

<!---->
- notebooks

- src/markdown

- src/slides

<a id="h.i4oajfuwzjy6" name="h.i4oajfuwzjy6"></a>

### Important note 

<!---->
- The search is non\-case\-sensitive. 

- While line numbers where the keyword is found will be shown, searches in .ipynb files are unable to display the correct line number.

<a id="h.4y7abqrr5ra7" name="h.4y7abqrr5ra7"></a>

## Gather Data for AI Training

<a id="h.8bqu8r5d188x" name="h.8bqu8r5d188x"></a>

### How to Use

To gather text content from all files within the repository, run the command: 

`make gatherData` 

This command collects data from various file types and places it in the trainingData directory. Supported file types include:

<!---->
- Markdown \(.md\)

- PowerPoint presentations \(.pptx\)

- Jupyter Notebooks \(.ipynb\)

- PDF documents \(.pdf\)

<a id="h.4mn1b54sui0n" name="h.4mn1b54sui0n"></a>

# Caution

<!---->
- Use quotation marks \(“\) to quote the command line arguments if it contains any space or reserved character.

- Avoid using repeated file names in the Google Drive folder to prevent issues with file downloads.

- It is recommended to use the&nbsp;`DEST`&nbsp;option to specify the destination location when downloading or converting documents.

   &nbsp;&nbsp;&nbsp;Manually changing the location of documents could result in broken links, which requires manual correction:

   - Incorrect image paths

      - Correction: Ensure that the source paths lead to the correct images in the&nbsp;`images`&nbsp;directory under the root repository directory.

   - Incorrect local paths to documents

      - Correction: Update the paths to the correct relative path to the linked document under the root repository directory.

<a id="h.nzjcs9n8poqv" name="h.nzjcs9n8poqv"></a>

# Requirements

The specified versions in the requirements are the versions used during development. If you encounter issues with lower versions, please consider updating the packages to match these versions.

Linux/MacOS:

<!---->
- GNU Make \(3.81\)

- Python \(3.12.3\)

- pip3 \(24.0\)

- npm \(10.5.0\)

- node \(v20.12.2\)

- [Homebrew](https://docs.brew.sh/Installation) \(4.3.6\)

Windows:

- [GNU Make](https://earthly.dev/blog/makefiles-on-windows/) \(3.81\) \- might require [choco](https://chocolatey.org/install) to install
- Python \(3.12.3\)

- pip3 \(24.0\)

- npm \(10.5.0\)

- node \(v20.12.2\)

- Since brew is not available on Windows, you may have to manually install the following packages if necessary:

   - [imagemagick](https://imagemagick.org/script/download.php) \(7.1.1\-33\) \- for cropping and resizing images during Google Docs to Markdown conversion

   - [pandoc](https://pandoc.org/installing.html) \(3.2\) \- for Markdown conversions

   - [pandoc\-crossref](https://github.com/lierdakil/pandoc-crossref) \- for Markdown conversions

   - [LaTeX](https://www.latex-project.org/get/) \- for Markdown to PDF conversions

   &nbsp;&nbsp;&nbsp;During&nbsp;`make build`, an error may occur if Brew is not installed. Please disregard this error.

<!--
<style>
th {
  font-weight: normal;
}
td {
  border: 2px solid black;
}
ol ol { 
  list-style-type: lower-alpha; 
}
ol ol ol { 
  list-style-type: lower-roman; 
}
img {
  max-width: 100%;
  height: auto;
  object-fit: contain;
}
</style>
-->
