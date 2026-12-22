const { readFileSync } = require("node:fs");
const { resolve } = require("node:path");
const { parseEnv } = require("node:util");

const apiUrl = process.env.NEXT_PUBLIC_API_URL ||
  parseEnv(readFileSync(resolve(__dirname, "../../.env"), "utf8")).NEXT_PUBLIC_API_URL;

if (!apiUrl) throw new Error("Укажите NEXT_PUBLIC_API_URL в корневом .env");

exports.apiUrl = apiUrl;
