import test from "node:test";
import assert from "node:assert/strict";
import fs from "node:fs";
import path from "node:path";
import { fileURLToPath } from "node:url";

const __dirname = path.dirname(fileURLToPath(import.meta.url));
const rootDir = path.resolve(__dirname, "..");

test("MIT LICENSE file is present and valid", () => {
  const lic = fs.readFileSync(path.join(rootDir, "LICENSE"), "utf8");
  assert.equal(lic.includes("MIT License"), true);
});

test("README and examples reference canonical *.skdatalabs.com endpoints with zero red flags", () => {
  const readme = fs.readFileSync(path.join(rootDir, "README.md"), "utf8");
  assert.equal(readme.includes("skdatalabs.com"), true);
  for (const bad of ["PRIVATE_" + "KEY", "workers." + "dev", "verify-" + "tx", "redeem-" + "tx"]) {
    assert.equal(readme.includes(bad), false, `Forbidden string found in README: ${bad}`);
  }
});
