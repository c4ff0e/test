const { readFileSync } = require("node:fs");
const { resolve } = require("node:path");
const { parseEnv } = require("node:util");

function readApiUrl() {
  const env = process.env.NEXT_PUBLIC_API_URL
    ? process.env
    : parseEnv(readFileSync(resolve(__dirname, "../../.env"), "utf8"));

  if (!env.NEXT_PUBLIC_API_URL) throw new Error("Укажите NEXT_PUBLIC_API_URL в .env");

  return env.NEXT_PUBLIC_API_URL.replace(/\$\{(BACKEND_HOST|BACKEND_PORT)\}/g, (_, key) => {
    const value = process.env[key] || env[key];
    if (!value) throw new Error(`Укажите ${key} в .env`);
    return value;
  });
}

exports.apiUrl = readApiUrl();
