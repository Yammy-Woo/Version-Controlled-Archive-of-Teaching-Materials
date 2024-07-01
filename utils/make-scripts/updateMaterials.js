import fs from 'node:fs';
import { removeDeleted } from './removeDeleted.js';

/* Paths where materials are placed */
const allMaterialsPaths = [
    "notebooks",
    "src",
    "resources",
]

// Code Reference: https://coderrocketfuel.com/article/recursively-list-all-the-files-in-a-directory-using-node-js
var getAllFiles = function(dirPath, arrayOfFiles) {
    const readFiles = fs.readdirSync(dirPath);

    arrayOfFiles = arrayOfFiles || [];

    readFiles.forEach(function(file) {
        if (fs.statSync(dirPath + "/" + file).isDirectory()) {
            arrayOfFiles = getAllFiles(dirPath + "/" + file, arrayOfFiles);
        } else {
            if (!file.startsWith(".") &&
                !(file.endsWith(".json") && fs.existsSync(dirPath + "/" + file.replace(".json", ".pptx")))
            ) {
                arrayOfFiles.push({
                    "id": "",
                    "name": file,
                    "mimeType": "",
                    "file": file,
                    "path": dirPath + "/",
                    "modifiedTime": "",
                });
            }
        }
    })

    return arrayOfFiles;
}

var files = [];
var converted_docs = [];
var slides = [];
const removed = await removeDeleted();

readConverted(async function() {
    fs.readFile("utils/make-scripts/allMaterials.json", function(err, data) {
        if (err) { console.log(err); }
    
        if (!data || data == "") {
            files = [];
        }
        else {
            files = JSON.parse(data);
        }
    
        // Delete records of removed files
        files = files.filter((file) => fs.existsSync(file.path + file.file));
        
        addFiles(converted_docs);
        addFiles(slides);

        for (let path of allMaterialsPaths){
            addFiles(getAllFiles(path));
        }
        
        fs.writeFileSync("utils/make-scripts/allMaterials.json", JSON.stringify(files, null, 4));
        fs.writeFileSync("utils/docs-to-md/scripts/converted-docs.json", JSON.stringify(converted_docs.sort((a, b) => a.path - b.path), null, 4));
        fs.writeFileSync("utils/getSlides/scripts/slides.json", JSON.stringify(slides.sort((a, b) => a.path - b.path), null, 4))
    });
});

function readConverted(callback) {
    readSlides(function() {
        if (!fs.existsSync("utils/docs-to-md/scripts/converted-docs.json")) { 
            callback();
            return;
        }
        fs.readFile("utils/docs-to-md/scripts/converted-docs.json", function(err, data) {
            if (err) { console.log(err); }
            converted_docs = !data || data == "" ? [] : JSON.parse(data);
            callback();
        })
    })
}

function readSlides(callback) {
    if (!fs.existsSync("utils/getSlides/scripts/slides.json")) { 
        callback();
        return;
    }
    fs.readFile("utils/getSlides/scripts/slides.json", function(err, data) {
        if (err) { console.log(err); }
            slides = data == "" ? [] : JSON.parse(data);
            callback();
    })
}

async function addFiles(newFiles) {
    for (let newFile of newFiles) {
        if (files.filter(file => (file.id == newFile.id && newFile.id != "") || file.path + file.file == newFile.path + newFile.file).length == 0) {
            let movedFile = removed.find(file => file.file == newFile.file);
            if (movedFile) {
                newFile.id = movedFile.id;
                newFile.name = movedFile.name
                newFile.mimeType = movedFile.mimeType
                newFile.modifiedTime = movedFile.modifiedTime;

                if (newFiles == converted_docs) {
                    converted_docs.push(newFile);
                }
                else if (newFiles == slides) {
                    slides.push(newFile);
                }
            }

            files.push(newFile);
        }
        else {
            files = files.map(file => {
                if ((file.id == newFile.id && newFile.id != "") || file.path + file.file == newFile.path + newFile.file) {
                    if (newFile.id != "") { file.id = newFile.id; }
                    file.file = newFile.file;
                    file.path = newFile.path;
                }
                return file;
            });
        }
    }
}