import { callFetch } from "../../docs-to-md/scripts/fetchGoogleDocs";

if (process.argv[2]) {
    const doc = await callFetch(process.argv[2])
    console.log(doc?.data?.title);
}