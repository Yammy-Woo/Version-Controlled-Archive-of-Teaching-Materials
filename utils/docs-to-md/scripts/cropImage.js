import sizeOf from "image-size";
import childProcess from "child_process";

export function cropImage(path, size, cropProperties) {
    sizeOf(path, function (err, dimensions) {
        let width = dimensions?.width;
        let height = dimensions?.height;
        let crop = "";

        const offsetLeft = width * (cropProperties.offsetLeft || 0);
        const offsetRight = width * (cropProperties.offsetRight || 0);
        const offsetTop = height * (cropProperties.offsetTop || 0);
        const offsetBottom = height * (cropProperties.offsetBottom || 0);
        const cropWidth = width - offsetLeft - offsetRight;
        const cropHeight = height - offsetTop - offsetBottom;

        crop = `-crop ${cropWidth}x${cropHeight}+${offsetLeft}+${offsetTop} +repage`;

        runShell(`convert "${path}" ${crop} -resize ${size.width.magnitude * 4 / 3}x${size.height.magnitude * 4 / 3} "${path}"`);
    })
}

function runShell(command) {
    return new Promise(() => {
        childProcess.exec(command);
    });
}