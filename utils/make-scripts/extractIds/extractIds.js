import fs from 'node:fs';

fs.readFile("utils/make-scripts/links.txt", "utf8", function(err, data) {
    if (err) throw err;
    const ids = data.split("\n").map((url) => url.split("=")[1].replace("&usp", "")).join("\n");

    fs.writeFileSync("utils/make-scripts/ids.txt", ids);
});