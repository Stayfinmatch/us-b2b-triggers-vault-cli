#!/usr/bin/env node
// Zero-dependency Node.js 18+ example: inspect USDOT FMCSA & SEC Form D schema fixtures ($0.00, 0 keys)
for (const path of ["/v1/datasets/fmcsa-brokers?sample=1", "/v1/datasets/sec-form-d?sample=1"]) {
  const res = await fetch(`https://b2b.skdatalabs.com${path}`);
  const data = await res.json();
  console.log(`[HTTP ${res.status}] ${path} -> isStaticSchemaFixture=${data.isStaticSchemaFixture}`);
}
