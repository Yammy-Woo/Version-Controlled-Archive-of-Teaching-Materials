import fs from 'node:fs';

export async function removeDeleted() {
  const files = ["utils/docs-to-md/scripts/converted-docs.json", "utils/getSlides/scripts/slides.json", "utils/make-scripts/allMaterials.json"]
  var removed = [];

  for (let file of files) {
    var records;
    if (!fs.existsSync(file)) { continue; }
    fs.readFile(file, function(err, data) {
      if (err) console.log(err);
      
      if (data == "") {
        records = [];
      }
      else {
        records = JSON.parse(data);
      }
    
      for (let [i, record] of records.entries()) {
        if (!fs.existsSync(record.path + record.file)) {
          removed.push(record);
          records.splice(i, 1);
        }

        if (!record.public) { continue; }
        for (let [publicRepo, path] of Object.entries(record.public)) {
          if (!fs.existsSync(publicRepo + path)) {
            delete record.public[publicRepo]
          }
        }
      }

      fs.writeFileSync(file, JSON.stringify(records, null, 4));
    }); 
  }
  return removed;
}