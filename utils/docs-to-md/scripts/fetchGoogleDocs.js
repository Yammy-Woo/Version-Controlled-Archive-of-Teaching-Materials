import { google } from "googleapis";
import fs from 'node:fs';

var oauth2Client;
var credentials;
fs.readFile("utils/setCreds/token.json", function(err, data) {
  if (err || data == "") {
    credentials = {}
  }
  else {
    credentials = JSON.parse(data);
  }

  oauth2Client = new google.auth.OAuth2(
    credentials?.client_id,
    credentials?.client_secret,
    credentials?.token_uri
  );

  oauth2Client.setCredentials({ refresh_token: credentials.refresh_token });
})

const docs = google.docs("v1");


export async function callFetch(docId) {
    if (!docId) { return }
    return await docs.documents.get({
      documentId: docId,
      auth: oauth2Client,
    });
}
  