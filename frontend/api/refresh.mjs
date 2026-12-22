import { writeFile } from "node:fs/promises";

const origin = process.env.NEXT_PUBLIC_API_URL || "http://127.0.0.1:8000";
const response = await fetch(new URL("/openapi.json", origin));
if (!response.ok) throw new Error(`OpenAPI: HTTP ${response.status}`);
const schema = await response.json();
if (!schema.openapi || !schema.paths) throw new Error("Expected an OpenAPI document");
if (!schema.paths["/api/accounts"]?.get || !schema.paths["/api/expenses"]?.get ||
    !schema.paths["/api/expenses"]?.post || !schema.paths["/api/expenses/{id}"]?.put || !schema.paths["/api/expenses/{id}"]?.delete) {
  throw new Error("Missing expenses API routes. The previous schema was kept.");
}
await writeFile(new URL("./openapi.json", import.meta.url), JSON.stringify(schema, null, 2) + "\n");
