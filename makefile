SHELL := /bin/bash
TARGET ?= 
LINK ?=

.PHONY: build updateDrive docs2md updateDocs getSlides updateSlides updateSlidesLinks updateOthers checkLinks checkFailedLinks updateLinks updateDates updateList updateAll search listAll clean

# Install necessary packages
build:
	npm install
	npm install docs-markdown
	npm install image-size --save
	pip3 install -r utils/requirements.txt --user
	pip3 install --upgrade google-api-python-client google-auth-httplib2 google-auth-oauthlib
	pip3 install nbconvert
	pip3 install jupyterlab
	pip3 install tika
	brew install imagemagick
	brew install pandoc
	brew install pandoc-crossref
	brew install basictex --cask
	exec "${SHELL}"

# Download all files within a given Google Drive folder
downloadDrive:
	@python3 utils/updateDrive/updateDrive.py "${LINK}" force
	@echo -e "\nDownloading Slides:\n"
	@make getSlides LINK=""
	@echo -e "\nDownloading Documents:\n"
	@make docs2md LINK=""
	@echo -e "\n============ Download Completed ============"
	@echo "The repository contains the following files:"
	@make listAll

# Update only modified files within a given Google Drive folder
updateDrive:
	@make updateList
	@python3 utils/updateDrive/updateDrive.py "${LINK}"
	@echo -e "\nDownloading Slides:\n"
	@make getSlides LINK=""
	@echo -e "\nDownloading Documents:\n"
	@make docs2md LINK=""
	@echo -e "\n============ Download Completed ============"
	@echo "The repository contains the following files:"
	@make listAll

# Convert Google Documents to Markdown files
docs2md:
	@make updateList
	@python3 utils/setCreds/setCreds.py
	@node utils/docs-to-md/scripts/docs-to-md.js "${LINK}" "${DEST}"
	@make updateList

# Update previously converted Google Documents
updateDocs:
	@make updateList
	@python3 utils/setCreds/setCreds.py
	@node utils/docs-to-md/scripts/docs-to-md.js "" "${TARGET}" update
	@make updateList

# Download Google Slides as .pptx files
getSlides:
	@python3 utils/getSlides/scripts/getSlides.py "${LINK}" "${DEST}"
	@make updateList

# Update previously downloaded Google Slides
updateSlides:
	@python3 utils/getSlides/scripts/getSlides.py "" "${TARGET}" update
	@make updateList

# Download documents that are neither Google Documents nor Google Slides
updateOthers:
	@python3 utils/updateDrive/updateDrive.py "${LINK}"

# Search for links and images in documents, store their information for subsequent checking, and perform checking
updateLinks:
	@make updateList
	@sh utils/checkLinks/scripts/findLinks.sh "${TARGET}"
	@python3 utils/checkLinks/scripts/updateLinks.py "${TARGET}"

# Check for broken links and images
checkLinks:
	@make updateList
	@python3 utils/checkLinks/scripts/checkLinks.py "${TARGET}"

# Only check failed links
checkFailedLinks:
	@make updateList
	@python3 utils/checkLinks/scripts/checkLinks.py failed

# Search for dates in slides and store their information
checkDates:
	@make updateList
	@python3 utils/checkDates/checkDates.py "${TARGET}"

# Update allMaterials.json to keep track of the downloaded files (Not commonly used manually)
updateList:
	@node utils/make-scripts/updateMaterials.js

# Update all files in the drive and search for broken links and dates
updateAll:
	@make updateDrive TARGET="${TARGET}"
	@make updateLinks
	@make updateDates
	@echo -e "\n============ Download Completed ============"
	@echo "The repository contains the following files:"
	@make listAll
	@echo "See utils/checkLinks/failed-links.csv to view broken links and missing images"
	@echo "See csv files in utils/updateDates/dates-csv/ to view all dates found in each slides"

# Upload selected folder to the public repository
updatePublic:
	@make updateList
	@python3 utils/updatePublic/updatePublic.py "${TARGET}" "${LINK}" "${DEST}"

# Commit changes made in a public repository
publishPublic:
	@make updateList
	@python3 utils/updatePublic/updatePublic.py "${TARGET}" "" "" publish

# Remove public repositories
removePublic:
	@sh utils/updatePublic/removePublic.sh "${TARGET}"

# Convert Markdown files to PDFs
md2pdf:
	@make updateList
	@python3 utils/mdConvert/md2pdf.py "${TARGET}" "${DEST}"

# Convert Markdown files to HTML files
md2html:
	@make updateList
	@python3 utils/mdConvert/md2html.py "${TARGET}" "${DEST}"

# Convert Markdown files to reveal.js
md2revealjs:
	@make updateList
	@python3 utils/mdConvert/md2revealjs.py "${TARGET}" "${DEST}"

# Convert Jupyter Notebooks files to reveal.js
nb2slides:
	@make updateList
	@python3 utils/mdConvert/nb2slides.py "${TARGET}" "${DEST}"

# Search for keywords
search:
	@sh utils/make-scripts/searchKeyword.sh

# List all downloaded files
listAll:
	@make updateList
	@node utils/make-scripts/listAll.js "${TARGET}"

# Generate training data from all files
gatherData:
	@make updateList
	@python3 utils/trainingData/trainingData.py

# Remove all downloaded files
clean:
	mv images/README/ ./  2>/dev/null; true
	mv images/scratchpad/ ./  2>/dev/null; true
	rm -rf images/* 2>/dev/null; true
	mv ./README/ images/ 2>/dev/null; true
	mv ./scratchpad/ images/ 2>/dev/null; true

	rm -f src/markdown/*/* 2>/dev/null; true
	rm -rf src/slides/* 2>/dev/null; true
	rm -rf notebooks/* 2>/dev/null; true
	mkdir notebooks/exercises/ 2>/dev/null; true
	mkdir notebooks/examples/ 2>/dev/null; true
	mkdir notebooks/solutions/ 2>/dev/null; true 

	rm -f resources/* 2>/dev/null; true
	rm -f utils/updateDates/dates-csv/* 2>/dev/null; true
	rm -rf utils/checkLinks/links-csv/* 2>/dev/null; true
	rm -f utils/docs-to-md/scripts/converted-docs.json 2>/dev/null; true
	rm -f utils/getSlides/scripts/slides.json 2>/dev/null; true
	mkdir utils/checkLinks/links-csv/slides/ 2>/dev/null; true
	rm -f utils/checkLinks/failed-links.csv 2>/dev/null; true

	make removePublic
	make updateList