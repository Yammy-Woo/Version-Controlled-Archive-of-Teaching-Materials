/* Modified from https://github.com/AnandChowdhary/docs-markdown/blob/master/index.ts */

import { appendFileSync, writeFileSync } from "fs";
import fs from 'node:fs';
import { image } from 'image-downloader';

import { callFetch } from "./fetchGoogleDocs.js"
import { cropImage } from "./cropImage.js";

const EXERCISES = "notebooks/exercises/";
const ASSIGNMENTS = "src/markdown/assignments/";
const CONTENTS = "src/markdown/content/";
const TESTING = "src/markdown/testing/"

var docIds;
var fileName;
var filePath;
var imgPath;
var imgCount = 0;
const converting_docs = [];

const links = process.argv.length >= 3 ? process.argv[2] : null;
var destination = process.argv.length >= 4 ? process.argv[3] : null;
const update = process.argv.includes("update") ? true : false;

destination = destination == "" ? "" :
  destination.endsWith(".md") ? destination.replace(fileName + ".md", ""): 
  destination.endsWith("/") ? destination : destination + "/";

var converted_docs;

fs.readFile("utils/docs-to-md/scripts/converted-docs.json", function(err, data) {
  if (err || data == "") {
    converted_docs = [];
  }
  else {
    converted_docs = JSON.parse(data);
  }

  getLinks(async function(docIds) {
    for (const docId of docIds) {
      try {
        const file = await callFetch(docId);
    
        /* Remove reserved characters from file name */
        fileName = validFileName(file.data.title);
        if (update && destination == "") {
          for (let converted_doc of converted_docs) {
            if (fileName + ".md" == converted_doc.file) {
              filePath = converted_doc.path;
              break;
            }
          }
        } else if (destination == "" || !fs.existsSync(destination)) { 
          filePath = findPath(fileName); 
        } else {
          filePath = destination.endsWith(".md") ? destination.replace(fileName + ".md", ""): 
            destination.endsWith("/") ? destination : destination + "/";
        }
        
        imgCount = 0;
        mkImagesDir(docId, file);
        converting_docs.push(convertDocs(docId, file));
      }
      catch (err) {
        console.log("Failed to convert the file " + docId)
        console.log("See utils/docs-to-md/err.log to find more information")
        appendFileSync("utils/docs-to-md/err.log", err + "\n\n")
      }
    }
    listConverted();
  })
});

var allMaterials;
fs.readFile("utils/make-scripts/allMaterials.json", function(_, data) {
  allMaterials = data == "" ? [] : JSON.parse(data);
});

function getLinks(callback) {
  if (update) {
    docIds = getIds(converted_docs);
    callback(docIds);
  } else if (links != "") {
    docIds = getIds(links.split(",").map((link) => link.trim()));
    callback(docIds);
  }
  else {
    // Read links from docs-links.txt
    fs.readFile("utils/docs-to-md/docs-links.txt", "utf8", (err, data) => {
      if (err) {
        console.error(err);
        return;
      }
    
      if (data.trim() == "") { docIds = []; }
      else { docIds = getIds(data.split("\n")); }
      callback(docIds);
    })
  }
}

function listConverted() {
  for (let converting_doc of converting_docs) {
    var flag = true;
    for (let converted_doc of converted_docs) {
      if (converting_doc.id == converted_doc.id) {
        flag = false;
        break;
      }
    }
    if (flag) { converted_docs.push(converting_doc); }
  }

  fs.writeFileSync(
    "utils/docs-to-md/scripts/converted-docs.json",
    JSON.stringify(converted_docs, null, 4),
  )
}

function getIds(data) {
  return data.map((line) => {
    if (update) {
      if (!line.file.endsWith(".md")) { return null; }
      if (destination == "" || 
        (destination.endsWith("/") && line.path.includes(destination)) ||
        destination == line.path || 
        destination == line.path + line.file ||
        (destination == line.file && line.path == "./")
      ) {
        return line.id;
      }
    }
    else {
      if (!line.includes("/")) {
        return line;
      }
      let docId = line.split("/")[5];
      if (!docId) {
        docId = line.split("=")[1]?.replace("&usp", "");
      }
      if (!docId) {
        let temp = line.split("_");
        docId = temp.slice(1).join("_")?.replace(".md", "");
      }
      return docId;
    }
  }).filter((docId) => docId);
}

function mkImagesDir() {
  let temp = filePath.replaceAll("../", "").replaceAll("./", "").split("/");
  imgPath = "../".repeat(temp.length - 1) + "images/" + fileName.replaceAll(" ", "_") + "/";

  // Create images directory with filename
  const imgDir = "images/" + fileName.replaceAll(" ", "_")
  try {
    if (!fs.existsSync(imgDir)) {
      fs.mkdirSync(imgDir);
    }
    else {
      for (const img of fs.readdirSync(imgDir)) {
        fs.unlink(imgDir + "/" + img, (err) => {
          if (err) {
            console.error(err);
          }
        });
      }
    }
  } catch (err) {
    console.error(err);
  }
}

function convertDocs(docId, file) {
  const markdown = doc2md(file.data);
  if (!fs.existsSync(filePath)) {
    fs.mkdirSync(filePath);
  }
  writeFileSync(filePath + fileName + ".md", markdown);
  console.log(fileName + " is now up-to-date.");
  // writeFileSync(`utils/docs-to-md/scripts/testing/${fileName}_testing.txt`, JSON.stringify(file.data, null, 4));

  return {
    id: docId,
    name: file.data.title,
    file: fileName + ".md",
    path: filePath.replaceAll("../", ""),
  };
}

function findPath(fileName) {
  if (fileName.toLowerCase().match(/.* *exercise.*/i)) {
    return EXERCISES;
  }
  if (fileName.match(/A[0-9]_.*/i)) {
    return ASSIGNMENTS;
  }
  if (fileName.match(/Testing.*/i)) {
    return TESTING;
  }
  return CONTENTS;
}

function doc2md(file) {
  let text = `---
title: '${file.title}'
documentId: ${file.documentId}
revisionId: ${file.revisionId}
documentLink: https://docs.google.com/document/d/${file.documentId}/
---
  
`;

  var lastList;
  var lastBullets = Array(9).fill(0);

  file.body?.content?.forEach((item) => {
    /**
     * Tables
     */
    if (item.table?.tableRows) {
      var header = true;
      item.table.tableRows.forEach(({ tableCells }) => {
        const textRows = [];
        tableCells?.forEach(({ content }) => {
          content?.forEach(({ paragraph }) => {
            const styleType =
              paragraph?.paragraphStyle?.namedStyleType || undefined;

            textRows.push(
              paragraph?.elements?.map((element) => styleElement(file, element, styleType)?.replace(/\s+/g, "").trim())
            );
          });
        });
        text += `| ${textRows.join(" | ")} |\n`;
        if (header) {
          text += `|${textRows?.map(() => "-").join("|")}|\n`;
          header = false;
        }
      });
    }

    /**
     * Paragraphs and lists (and images)
     */
    if (item.paragraph && item.paragraph.elements) {
      const styleType =
        item?.paragraph?.paragraphStyle?.namedStyleType || undefined;

      const headingId = 
        item?.paragraph?.paragraphStyle?.headingId || undefined;

      const indentFirstLine = Math.floor(item?.paragraph?.paragraphStyle?.indentFirstLine?.magnitude / 36);
      /* Add indent */
      if (!item.paragraph?.bullet && indentFirstLine > 0) {
        text += "   " + "&nbsp;".repeat(indentFirstLine * 6 - 3);
      }

      const bullet = item.paragraph?.bullet;
      if (bullet?.listId) {
        if (bullet?.listId != lastList) {
          text += "<!---->\n";
          lastList = bullet?.listId;
          lastBullets = Array(9).fill(0);
        }
        const nestingLevel = bullet.nestingLevel || 0;
        lastBullets[nestingLevel]++;
        for (let i = nestingLevel + 1; i < lastBullets.length; i++) {
          lastBullets[i] = 0;
        }

        const listDetails = file.lists?.[bullet.listId];
        const glyphFormat =
          listDetails?.listProperties?.nestingLevels?.[0].glyphFormat || "";
        const padding = "   ".repeat(nestingLevel);
        if (["[%0]", "%0."].includes(glyphFormat)) {
          text += `${padding}${lastBullets[nestingLevel]}. `;
        } else {
          text += `${padding}- `;
        }
      }

      /**
       * Wrap text images
       */
      if (item.paragraph.positionedObjectIds) { 
        for (const positionedObjectId of item.paragraph.positionedObjectIds) {
          const obj = file.positionedObjects[positionedObjectId];
          const url = obj.positionedObjectProperties?.embeddedObject?.imageProperties?.contentUri;
          const crop = obj.positionedObjectProperties?.embeddedObject?.imageProperties?.cropProperties;
          const size = obj.positionedObjectProperties?.embeddedObject?.size;
          text += `![image](${downloadImage(url, crop, size)})\n\n`;
        }
      }
      
      item.paragraph.elements.forEach((element) => {
        /**
         * Page break
         */
        // if (element.pageBreak) {
        //   text += `\n<div style="page-break-after: always; visibility: hidden;">\n\n---\n\n</div>`;
        // }

        if ((element.textRun && content(element) && content(element) !== "\n") || element.inlineObjectElement || element.richLink) {
          text += styleElement(file, element, styleType, headingId);
        }

      });
      text += bullet?.listId
        ? (text.split("\n").pop() || "").trim().endsWith("\n")
          ? ""
          : "\n\n"
        : "\n\n";
    }
  });

  const lines = text.split("\n");
  const linesToDelete = [];
  lines.forEach((line, index) => {
    if (index > 2) {
      if (
        !line.trim() &&
        ((lines[index - 1] || "").trim().startsWith("1. ") ||
          (lines[index - 1] || "").trim().startsWith("- ")) &&
        ((lines[index + 1] || "").trim().startsWith("1. ") ||
          (lines[index + 1] || "").trim().startsWith("- "))
      )
        linesToDelete.push(index);
    }
  });

  /* Avoid extra bold/italic characters */
  try {
    for (const match of text.match(/[^\\|^\n]\*\*\*\*/gi)) {
      text = text.replace(match, match[0]);
    }
  } catch {}
    
  try {
    for (const match of text.match(/[^\\|^\n]\_\_/gi)) {
      text = text.replace(match, match[0]);
    }
  } catch {}

  text += styles;
  text = text
    .split("\n")
    .filter((_, i) => !linesToDelete.includes(i))
    .join("\n");
  return text.replace(/\n\s*\n\s*\n/g, "\n\n") + "\n";
};

const styleElement = (
  file,
  element,
  styleType,
  headingId = null
) => {
  const anchor = headingId ? `<a id="${headingId}" name="${headingId}"></a>` : "";

  /**
   * Inline images
   */
  if (element.inlineObjectElement) {
    const obj = file.inlineObjects[element.inlineObjectElement.inlineObjectId];
    const url = obj.inlineObjectProperties?.embeddedObject?.imageProperties?.contentUri;
    const crop = obj.inlineObjectProperties?.embeddedObject?.imageProperties?.cropProperties;
    const size = obj.inlineObjectProperties?.embeddedObject?.size;
    return `![image](${downloadImage(url, crop, size)})\n`;
  } else if (styleType === "TITLE") {
    return `${anchor}\n\n${textStyle(element)}==============`;
  } else if (styleType === "SUBTITLE") {
    return `${anchor}\n\n_${(textStyle(element) || "").trim()}_`;
  } else if (styleType === "HEADING_1") {
    return `${anchor}\n\n# ${textStyle(element)}`;
  } else if (styleType === "HEADING_2") {
    return `${anchor}\n\n## ${textStyle(element)}`;
  } else if (styleType === "HEADING_3") {
    return `${anchor}\n\n### ${textStyle(element)}`;
  } else if (styleType === "HEADING_4") {
    return `${anchor}\n\n#### ${textStyle(element)}`;
  } else if (styleType === "HEADING_5") {
    return `${anchor}\n\n##### ${textStyle(element)}`;
  } else if (styleType === "HEADING_6") {
    return `${anchor}\n\n###### ${textStyle(element)}`;
  } else {
    return `${anchor}${textStyle(element)}`;
  }
};

function textStyle(element) {
  var style = element.textRun?.textStyle || element.richLink.textStyle;
  var elemContent = content(element);

  if (style?.backgroundColor?.color) {
    let colour = style?.backgroundColor?.color?.rgbColor;
    let red = colour.red * 255 || 0;
    let green = colour.green * 255 || 0;
    let blue = colour.blue * 255 || 0;
    if (!(red == 255 && green == 255 && blue == 255)) {
      elemContent = `<mark style="background: rgb(${red}, ${green}, ${blue})!important">${elemContent}</mark>`
    }
  }

  if (style?.fontSize) {
    elemContent = `<span style="font-size:${style?.fontSize.magnitude}pt;">${elemContent}</span>`
  }

  if (style?.italic) {
    elemContent = "&nbsp;".repeat(elemContent.length - elemContent.trimLeft().length) +
      `_${elemContent.trim()}_` + 
      "&nbsp;".repeat(elemContent.length - elemContent.trimRight().length);
  } 
  
  if (
    style?.bold || 
    (style?.underline && !style?.link?.url)
  ) {
    elemContent = "&nbsp;".repeat(elemContent.length - elemContent.trimLeft().length) +
      `**${elemContent.trim()}**` +
      "&nbsp;".repeat(elemContent.length - elemContent.trimRight().length);
  }

  return elemContent;
}

const content = (
  element
) => {
  const textRun = element?.textRun;
  
  if (
    element.textRun?.textStyle?.weightedFontFamily?.fontFamily == "Courier New" && 
    textRun?.content.trim() != ""
  ) {
    const text = textRun?.content;
    if (textRun?.textStyle?.link?.url) {
      let url = textRun?.textStyle?.link?.url;
      if (/https:\/\/(docs|drive).google.com\/.*/i.test(url)) {
        return `[\`${text}\`](${url2Path(url)})`;
      }
      return `[\`${text}\`](${url})`;
    }
    if (textRun?.textStyle?.link) {
      return `[${text}](#${textRun.textStyle.link.headingId})`;
    }

  return "&nbsp;".repeat(text.length - text.trimLeft().length) +
    `\`${text.trim()}\`` +
    "&nbsp;".repeat(text.length - text.trimRight().length);
  }

  const text = escapeCharacters(tabCharacters(textRun?.content || element.richLink?.richLinkProperties?.title));

  if (element.richLink) {
    let url = element.richLink.richLinkProperties.uri;
    if (/https:\/\/(docs|drive).google.com\/.*/i.test(url)) {
      return `[${text}](${url2Path(url)})`;
    }
    return `[${text}](${url})`;
  }

  if (textRun?.textStyle?.link?.url) {
    let url = textRun?.textStyle?.link?.url;
    if (/https:\/\/(docs|drive).google.com\/.*/i.test(url)) {
      return `[${text}](${url2Path(url)})`;
    }
    return `[${text}](${url})`;
  }

  if (textRun?.textStyle?.link) {
    return `[${text}](#${textRun.textStyle.link.headingId})`;
  }
    
  return text || undefined;
};

function url2Path(url) {
  let temp = url.split("/");
  var docId;
  if ("e" in temp) {
    docId = temp[6]
  }
  else if (temp.length >= 8) {
    docId = temp[7]
  }
  else if (temp.length >= 6) {
    docId = temp[5]
  }  
  else{
    docId = url.split("=")[1].replace("&usp", "")
  }

  if (!docId) { return url }

  for (let material of allMaterials) {
    if (docId == material.id) {
      return (filePath == "./" ? "" : "../".repeat(filePath.split("/").length - 1)) + material.path + material.file;
    }
  }

  return url;
}

function tabCharacters(line) {
  return line.replaceAll("\u000b", "\n\n");
}

function escapeCharacters(line) {
  const chars = ['\\', '`', '*', '_', '{', '}', '[', ']', '<', '>', '(', ')', '#', '+', '-', '!', '|'];
  for (const char of chars) {
    line = line?.replaceAll(char, '\\' + char);
  }

  return line;
}

function downloadImage(url, crop, size) {
  if (!url) { return "" }
  imgCount++;
  var imgName = imgCount + ".png";
  
  const filePath = "images/" + fileName.replaceAll(" ", "_") + "/" + imgName;

  image({
    url,
    dest: "../../" + filePath,

  }).then(() => {
      cropImage(filePath, size, crop);
  }).catch((err) => {
    console.log("Failed to download: " + url);
    console.error(err);
  })

  return imgPath + imgName;
}

/* Remove reserved characters from file name */
function validFileName(fileName) {
  const reservedChars = ['\\', '/', ':', '*', '?', '\"', '<', '>', '|'];
  for (const char of reservedChars) {
    fileName = fileName.replaceAll(char, "");
  }
  return fileName.replaceAll(" ", "_");
}

/* Styles */
const styles = `<!--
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
-->`;

export { callFetch };