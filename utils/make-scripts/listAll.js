import fs from 'node:fs';

const target = process.argv.length >= 3 ? process.argv[2].trim("/") + "/" : null;
fs.readFile("utils/make-scripts/allMaterials.json", function(err, data) {
    if (err) throw err;
    
    if (data != "") {
        const files = []
        for (let doc of JSON.parse(data)) {
            if (!target || doc.path == target || (doc.path + doc.file).includes(target)) {
                files.push(doc.path + doc.file);
            }
        }

        files.sort();
        console.log(files.join("\n"))
    }
});