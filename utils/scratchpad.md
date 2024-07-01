---
title: 'scratchpad'
documentId: 1qIpDe2-0ox1NeSEPbZaHDZCsegDoO-sd8gOgzUYOa8M
revisionId: ALBJ4LuuqYCcwlmo5ui9SnwhBYAbyksjbwZl1JMe21t9Rob2YgwG2izGGwA-BsD-EyrXDzVAlAh0G6PWq4cA
documentLink: https://docs.google.com/document/d/1qIpDe2-0ox1NeSEPbZaHDZCsegDoO-sd8gOgzUYOa8M/
---
  
<a id="h.opm097rqkmfs" name="h.opm097rqkmfs"></a>

Manual
==============

<a id="h.qkqy1rk6ykco" name="h.qkqy1rk6ykco"></a>

# Content

<!---->
- **<span style="font-size:12pt;">[Installation](#h.unr2gug0mpcs)</span>**
   - **<span style="font-size:12pt;">[build](#h.yida9vr3m6hg)</span>**
- **<span style="font-size:12pt;">[Download all files in Drive](#h.bt0fm1o97nl8)</span>**
   - **<span style="font-size:12pt;">[downloadDrive](#h.sjhvnkuzqimv)</span>**
   - **<span style="font-size:12pt;">[updateDrive](#h.1i5bdsf3qci8)</span>**
   - **<span style="font-size:12pt;">[updateAll](#h.u3ut4nwh51l)</span>**
   - **<span style="font-size:12pt;">[updateOthers](#h.sfyleiz8yphk)</span>**
- **<span style="font-size:12pt;">[Download Google Documents as Markdown files](#h.v83vk6vzjbr3)</span>**
   - **<span style="font-size:12pt;">[docs2md](#h.nn6lzpzhkbrb)</span>**
   - **<span style="font-size:12pt;">[updateDocs](#h.7iiv7b8qb7c0)</span>**
- **<span style="font-size:12pt;">[Download Google Slides](#h.c4qa893v3v8x)</span>**
   - **<span style="font-size:12pt;">[getSlides](#h.jpt5mfaz6oe1)</span>**
   - **<span style="font-size:12pt;">[updateSlides](#h.ndsmz0uhcbi1)</span>**
- **<span style="font-size:12pt;">[Checking Broken Links](#h.k1896f5wa88d)</span>**
   - **<span style="font-size:12pt;">[updateLinks](#h.e0j07rejnxli)</span>**
   - **<span style="font-size:12pt;">[checkLinks](#h.okuqhldr42pr)</span>**
   - **<span style="font-size:12pt;">[checkFailedLinks](#h.ut9zxlyxx45f)</span>**
- **<span style="font-size:12pt;">[Searching for Dates in Slides](#h.af7d1myq7u7e)</span>**
   - **<span style="font-size:12pt;">[checkDates](#h.yqp43edi0ktg)</span>**
- **<span style="font-size:12pt;">[Uploading Files to Public Repository](#h.cepe4foztes2)</span>**
   - **<span style="font-size:12pt;">[updatePublic](#h.mdg7e2jl2lx)</span>**
   - **<span style="font-size:12pt;">[publishPublic](#h.2q2r1ueufexo)</span>**
   - **<span style="font-size:12pt;">[removePublic](#h.ko8labg84zpz)</span>**
- **<span style="font-size:12pt;">[Markdown Conversions](#h.80zey91b7qoy)</span>**
   - **<span style="font-size:12pt;">[md2pdf](#h.nyj8wsjnmxsn)</span>**
   - **<span style="font-size:12pt;">[md2html](#h.fq19lxrh220w)</span>**
   - **<span style="font-size:12pt;">md2revealjs
</span>**

- **<span style="font-size:12pt;">[Searching for Keywords in Files](#h.l0x6h46044r4)</span>**
   - **<span style="font-size:12pt;">[search](#h.un21cj7r056t)</span>**
- **<span style="font-size:12pt;">[Others](#h.wu62effvtg83)</span>**
   - **<span style="font-size:12pt;">[listAll](#h.x182006cny0o)</span>**
   - **<span style="font-size:12pt;">[clean](#h.nmfhefxvsd5)</span>**

<a id="h.unr2gug0mpcs" name="h.unr2gug0mpcs"></a>

# Installation

<a id="h.yida9vr3m6hg" name="h.yida9vr3m6hg"></a>

## <span style="font-size:16pt;">build
</span>

<span style="font-size:12pt;">`make build`&nbsp;</span>

<!---->
- <span style="font-size:12pt;">Install necessary packages
</span>

<a id="h.bt0fm1o97nl8" name="h.bt0fm1o97nl8"></a>

# Download all files in Drive

<a id="h.sjhvnkuzqimv" name="h.sjhvnkuzqimv"></a>

## downloadDrive

<span style="font-size:12pt;">`make downloadDrive LINK=<link>`&nbsp;</span>

<!---->
- <span style="font-size:12pt;">Download all files within a given Google Drive folder
</span>

- <span style="font-size:12pt;">Replace</span><span style="font-size:12pt;">&nbsp;`<link>`&nbsp;</span><span style="font-size:12pt;">with the actual link to the Google Drive folder you want to download from.
</span>

<a id="h.1i5bdsf3qci8" name="h.1i5bdsf3qci8"></a>

## updateDrive

<span style="font-size:12pt;">`make updateDrive LINK=<link>`&nbsp;</span>

- <span style="font-size:12pt;">Update only modified</span><span style="font-size:12pt;"> files within a given Google Drive folder
</span>

- <span style="font-size:12pt;">Replace</span><span style="font-size:12pt;">&nbsp;`<link>`&nbsp;</span><span style="font-size:12pt;">with the actual link to the Google Drive folder you want to download from.
</span>

<a id="h.u3ut4nwh51l" name="h.u3ut4nwh51l"></a>

## updateAll 

<span style="font-size:12pt;">`make updateAll`&nbsp;&nbsp;</span>

<!---->
- <span style="font-size:12pt;">Update all files in the drive and search for broken links and dates
</span>

<a id="h.sfyleiz8yphk" name="h.sfyleiz8yphk"></a>

## updateOthers

<span style="font-size:12pt;">`make updateOthers`&nbsp;</span>

<!---->
- <span style="font-size:12pt;">Download documents that are neither Google Documents nor Google Slides
</span>

<a id="h.v83vk6vzjbr3" name="h.v83vk6vzjbr3"></a>

# Download Google Documents as Markdown files

<a id="h.nn6lzpzhkbrb" name="h.nn6lzpzhkbrb"></a>

## docs2md

<span style="font-size:12pt;">`make docs2md LINK=<link> DEST=<destination>`&nbsp;</span>

<!---->
- <span style="font-size:12pt;">Convert Google Documents to markdown files
</span>

- <span style="font-size:12pt;">`<link>`&nbsp;</span><span style="font-size:12pt;">: the link\(s\) of the Google document. If multiple links are provided, separate them by a comma \(,\).
</span>

- <span style="font-size:12pt;">`<destination>`&nbsp;</span><span style="font-size:12pt;">: the directory where the converted Markdown files will be located.
</span>

- <span style="font-size:12pt;">If</span><span style="font-size:12pt;">&nbsp;`<destination>`&nbsp;</span><span style="font-size:12pt;">is not specified, the converted markdown files will be organised according to the structure outlined in the File Organization section of README.md. 
</span>

- <span style="font-size:12pt;">Alternatively, Google Document links can be added by including the URLs in utils/docs\-to\-md/docs\-links.txt.
</span>

<a id="h.7iiv7b8qb7c0" name="h.7iiv7b8qb7c0"></a>

## updateDocs

<span style="font-size:12pt;">`make updateDocs TARGET=<target>`&nbsp;</span>

<!---->
- <span style="font-size:12pt;">Update previously converted Google Documents
</span>

- <span style="font-size:12pt;">`<target>`&nbsp;</span><span style="font-size:12pt;">: the path to the file or directory you want to update. 
</span>

- <span style="font-size:12pt;">If a directory is specified, all Google Documents within the directory will be updated to the latest version. 
</span>

- <span style="font-size:12pt;">If</span><span style="font-size:12pt;">&nbsp;`TARGET`&nbsp;</span><span style="font-size:12pt;">is not specified, all Google Documents within the repository will be updated.
</span>

<a id="h.c4qa893v3v8x" name="h.c4qa893v3v8x"></a>

# Download Google Slides

<a id="h.jpt5mfaz6oe1" name="h.jpt5mfaz6oe1"></a>

## getSlides

<span style="font-size:12pt;">`make getSlides LINK=<link> DEST=<destination>`&nbsp;</span>

<!---->
- <span style="font-size:12pt;">Download Google Slides as .pptx files and store the list of text contents and links for each slide
</span>

- <span style="font-size:12pt;">`<link>`&nbsp;</span><span style="font-size:12pt;">: the link\(s\) of the Google Slides. If multiple links are provided, separate them by a comma \(,\). 
</span>

- <span style="font-size:12pt;">`<destination>`&nbsp;</span><span style="font-size:12pt;">: the directory where the slides will be located.
</span>

- <span style="font-size:12pt;">If</span><span style="font-size:12pt;">&nbsp;`<destination>`&nbsp;</span><span style="font-size:12pt;">is not specified, the downloaded slides will be located in src/slides.
</span>

- <span style="font-size:12pt;">Alternatively, Google Slides links can be added by including the URLs in utils/getSlides/slides\-links.txt.
</span>

<a id="h.ndsmz0uhcbi1" name="h.ndsmz0uhcbi1"></a>

## updateSlides

<span style="font-size:12pt;">`make updateSlides TARGET=<target>`&nbsp;</span>

<!---->
- <span style="font-size:12pt;">Update previously downloaded Google Slides
</span>

- <span style="font-size:12pt;">`<target>`&nbsp;</span><span style="font-size:12pt;">: the path to the file or directory you want to update. 
</span>

- <span style="font-size:12pt;">If a directory is specified, all Google Slides within the directory will be updated to the latest version. 
</span>

- <span style="font-size:12pt;">If</span><span style="font-size:12pt;">&nbsp;`TARGET`&nbsp;</span><span style="font-size:12pt;">is not specified, all Google Slides within the repository will be updated.
</span>

<a id="h.k1896f5wa88d" name="h.k1896f5wa88d"></a>

# Checking Broken Links

<a id="h.e0j07rejnxli" name="h.e0j07rejnxli"></a>

## updateLinks

<span style="font-size:12pt;">`make updateLinks TARGET=<target>`&nbsp;</span>

<!---->
- <span style="font-size:12pt;">Search for links and images in documents, store their information for subsequent checking, and perform checking
</span>

- <span style="font-size:12pt;">`<target>`&nbsp;</span><span style="font-size:12pt;">is optional and can refer to a directory or file. If</span><span style="font-size:12pt;">&nbsp;`<target>`&nbsp;</span><span style="font-size:12pt;">is not given, the action will apply to all directories used to store markdown files and slides
</span>

<a id="h.okuqhldr42pr" name="h.okuqhldr42pr"></a>

## checkLinks

<span style="font-size:12pt;">`make checkLinks TARGET=<target>`&nbsp;</span>

<!---->
- <span style="font-size:12pt;">Check for broken links and images
</span>

- <span style="font-size:12pt;">`<target>`&nbsp;</span><span style="font-size:12pt;">is optional and can refer to a directory or file. If</span><span style="font-size:12pt;">&nbsp;`<target>`&nbsp;</span><span style="font-size:12pt;">is not given, the action will apply to all directories used to store markdown files and slides.
</span>

<a id="h.ut9zxlyxx45f" name="h.ut9zxlyxx45f"></a>

## checkFailedLinks 

<span style="font-size:12pt;">`make checkFailedLinks`&nbsp;</span>

<!---->
- <span style="font-size:12pt;">Only perform checking on failed links
</span>

<a id="h.af7d1myq7u7e" name="h.af7d1myq7u7e"></a>

# Searching for Dates

<a id="h.yqp43edi0ktg" name="h.yqp43edi0ktg"></a>

## checkDates

<span style="font-size:12pt;">`make checkDates TARGET=<target>`&nbsp;</span>

<!---->
- <span style="font-size:12pt;">Search for dates in slides and store their information in csv files
</span>

- <span style="font-size:12pt;">`<target>`&nbsp;</span><span style="font-size:12pt;">\(optional\): Specifies the directory or file to be searched. If not provided, the action will apply to all converted Markdown files within the repository.
</span>

- <span style="font-size:12pt;">The information of all dates in each document will be stored in a CSV file, named after the document, and located in utils/updateDates/dates\-csv.</span>

<a id="h.cepe4foztes2" name="h.cepe4foztes2"></a>

# Uploading Files to Public Repository

<a id="h.mdg7e2jl2lx" name="h.mdg7e2jl2lx"></a>

## updatePublic

<span style="font-size:12pt;">`make updatePublic TARGET=<target> LINK=<link> DEST=<destination>`</span>

<!---->
- <span style="font-size:12pt;">Upload selected folder to the public repository
</span>

- <span style="font-size:12pt;">`<target>`&nbsp;</span><span style="font-size:12pt;">\(optional\): Specifies the name of the folder you want to upload. If not provided, it defaults to uploading all folders specified in public.json.
</span>

- <span style="font-size:12pt;">`<link>`&nbsp;</span><span style="font-size:12pt;">\(optional\): Specifies the URL of the public repository. Use this parameter only when you are adding a new public repository.
</span>

- <span style="font-size:12pt;">`<destination>`&nbsp;</span><span style="font-size:12pt;">\(optional\): Specifies the relative path of the public repository within the repository. This is useful when there are multiple repositories to distinguish between them. If not provided, it defaults to the first repository in the</span><span style="font-size:12pt;">&nbsp;`public/`&nbsp;</span><span style="font-size:12pt;">directory.
</span>

<a id="h.2q2r1ueufexo" name="h.2q2r1ueufexo"></a>

## publishPublic

<span style="font-size:12pt;">`make publishPublic TARGET=<target> DEST=<destination>`&nbsp;</span>

<!---->
- <span style="font-size:12pt;">Commit the changes made in the public repository
</span>

- <span style="font-size:12pt;">`<target>`&nbsp;</span><span style="font-size:12pt;">\(optional\): Specifies the name of the folder you want to upload. If not provided, it defaults to uploading all folders specified in public.json.
</span>

- <span style="font-size:12pt;">`<destination>`&nbsp;</span><span style="font-size:12pt;">\(optional\): Specifies the relative path of the public repository within the repository. This is useful when there are multiple repositories to distinguish between them. If not provided, it defaults to the first repository in the</span><span style="font-size:12pt;">&nbsp;`public/`&nbsp;</span><span style="font-size:12pt;">directory.
</span>

<a id="h.ko8labg84zpz" name="h.ko8labg84zpz"></a>

## removePublic

<span style="font-size:12pt;">`make removePublic TARGET=<target>`&nbsp;</span>

<!---->
- <span style="font-size:12pt;">Remove public repositories
</span>

- <span style="font-size:12pt;">`<target>`&nbsp;</span><span style="font-size:12pt;">\(optional\): Specifies the public repository you want to remove from the repository. If not provided, it defaults to removing all public repositories.
</span>

<a id="h.80zey91b7qoy" name="h.80zey91b7qoy"></a>

# Markdown Conversions

<a id="h.nyj8wsjnmxsn" name="h.nyj8wsjnmxsn"></a>

## md2pdf

<span style="font-size:12pt;">`make md2pdf TARGET=<target> DEST=<destination>`&nbsp;</span>

<!---->
- <span style="font-size:12pt;">Convert Markdown files to PDFs
</span>

- <span style="font-size:12pt;">`<target>`&nbsp;</span><span style="font-size:12pt;">\(optional\): Specifies the directory of files or file to convert. If not provided, all Markdown files within the repository will be converted.
</span>

- <span style="font-size:12pt;">`<destination>`&nbsp;</span><span style="font-size:12pt;">\(optional\): Specifies the directory or file where the converted PDFs will be placed. If not provided, the PDFs will be placed in the same directory as the original Markdown files.
</span>

<a id="h.fq19lxrh220w" name="h.fq19lxrh220w"></a>

## md2html

<span style="font-size:12pt;">`make md2html TARGET=<target> DEST=<destination>`&nbsp;</span>

- <span style="font-size:12pt;">Convert Markdown files to HTML files
</span>

- <span style="font-size:12pt;">`<target>`&nbsp;</span><span style="font-size:12pt;">\(optional\): Specifies the directory of files or file to convert. If not provided, all Markdown files within the repository will be converted.
</span>

- <span style="font-size:12pt;">`<destination>`&nbsp;</span><span style="font-size:12pt;">\(optional\): Specifies the directory or file where the converted HTML files will be placed. If not provided, the HTML files will be placed in the same directory as the original Markdown files.
</span>

<a id="h.8r9aely3h15o" name="h.8r9aely3h15o"></a>

## md2revealjs

<span style="font-size:12pt;">`make md2revealjs TARGET=<target> DEST=<destination>`&nbsp;</span>

<!---->
- <span style="font-size:12pt;">Convert Markdown files to reveal.js files
</span>

- <span style="font-size:12pt;">`<target>`&nbsp;</span><span style="font-size:12pt;">\(optional\): Specifies the directory of files or file to convert. If not provided, all Markdown files within the repository will be converted.
</span>

- <span style="font-size:12pt;">`<destination>`&nbsp;</span><span style="font-size:12pt;">\(optional\): Specifies the directory or file where the converted reveal.js files will be placed. If not provided, the reveal.js files will be placed in the same directory as the original Markdown files.
</span>

<a id="h.3o9nl03lfl6j" name="h.3o9nl03lfl6j"></a>

## nb2slides

<span style="font-size:12pt;">`make nb2slides TARGET=<target> DEST=<destination>`&nbsp;</span>

- <span style="font-size:12pt;">Convert Jupyter Notebooks files to reveal.js files
</span>

- <span style="font-size:12pt;">`<target>`&nbsp;</span><span style="font-size:12pt;">\(optional\): Specifies the directory of files or file to convert. If not provided, all .ipynb files within the repository will be converted.
</span>

- <span style="font-size:12pt;">`<destination>`&nbsp;</span><span style="font-size:12pt;">\(optional\): Specifies the directory or file where the converted reveal.js files will be placed. If not provided, the reveal.js files will be placed in the same directory as the original Markdown files.</span>

<a id="h.l0x6h46044r4" name="h.l0x6h46044r4"></a>

# Searching for Keywords in Files

<a id="h.un21cj7r056t" name="h.un21cj7r056t"></a>

## search 

<span style="font-size:12pt;">`make search`&nbsp;</span>

<!---->
- <span style="font-size:12pt;">Search for keywords
</span>

- <span style="font-size:12pt;">To search for a keyword, type the keyword and press Enter.
</span>

- <span style="font-size:12pt;">To quit the search, press Enter without typing any character
</span>

<a id="h.wu62effvtg83" name="h.wu62effvtg83"></a>

# Others

<a id="h.x182006cny0o" name="h.x182006cny0o"></a>

## listAll

<span style="font-size:12pt;">`make listAll TARGET=<target>`&nbsp;</span>

<!---->
- <span style="font-size:12pt;">List all downloaded files within</span><span style="font-size:12pt;">&nbsp;`<target>`</span><span style="font-size:12pt;">, where </span><span style="font-size:12pt;">&nbsp;`<target>`&nbsp;</span><span style="font-size:12pt;">is a directory path
</span>

- <span style="font-size:12pt;">If</span><span style="font-size:12pt;">&nbsp;`<target>`&nbsp;</span><span style="font-size:12pt;">is not given, all downloaded files within the repository will be displayed.
</span>

<a id="h.d4ecb0u020xn" name="h.d4ecb0u020xn"></a>

## gatherData

<span style="font-size:12pt;">`make gatherData`</span><span style="font-size:12pt;"> 
</span>

<!---->
- <span style="font-size:12pt;">Gather text content from all files within the repository for AI training
</span>

- <span style="font-size:12pt;">The gathered data will be placed in the</span><span style="font-size:12pt;">&nbsp;`trainingData`&nbsp;</span><span style="font-size:12pt;">directory
</span>

<a id="h.nmfhefxvsd5" name="h.nmfhefxvsd5"></a>

## clean

<span style="font-size:12pt;">`make clean`&nbsp;</span>

<!---->
- <span style="font-size:12pt;">Remove all downloaded files, including CSV files and JSON files storing information of the downloaded files, as well as resources
</span>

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
