import { writeFile } from "node:fs/promises";
import { apiUrl } from "./env.cjs";

const response = await fetch(new URL("/openapi.json", apiUrl));
if (!response.ok) throw new Error(`OpenAPI: HTTP ${response.status}`);
const schema = await response.json();
if (!schema.openapi || !schema.paths) throw new Error("Expected an OpenAPI document");
if (!schema.paths["/api/accounts"]?.get || !schema.paths["/api/expenses"]?.get ||
    !schema.paths["/api/expenses"]?.post || !schema.paths["/api/expenses/{id}"]?.put || !schema.paths["/api/expenses/{id}"]?.delete) {
  throw new Error("Missing expenses API routes. The previous schema was kept.");
}
await writeFile(new URL("./openapi.json", import.meta.url), JSON.stringify(schema, null, 2) + "\n");
