# CNC-Costing-Calculator

<p align="center"><img src="assets/social_preview.png" alt="CNC-Costing-Calculator banner" width="100%" /></p>

[![CI](https://github.com/m-zeeshanbaitussalam/CNC-Costing-Calculator/actions/workflows/ci.yml/badge.svg)](https://github.com/m-zeeshanbaitussalam/CNC-Costing-Calculator/actions/workflows/ci.yml)
[![Live App](https://img.shields.io/badge/Live%20WASM%20App-GitHub%20Pages-0ea5e9)](https://m-zeeshanbaitussalam.github.io/CNC-Costing-Calculator/)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

**100% browser-based, client-side CNC Machining & Tool-Wear Costing Calculator** powered by a compressed external OpenCASCADE WebAssembly (`occt-import-js.wasm.gz`) geometry kernel — uploaded `.STEP` and G-code files never leave your computer.

**Live Web App:** https://m-zeeshanbaitussalam.github.io/CNC-Costing-Calculator/

## Bundle Architecture Upgrade
To eliminate the slow `10.29 MB` monolithic HTML download on GitHub Pages and mobile devices, the base64-encoded OpenCASCADE kernel was extracted and gzip-compressed into a cacheable binary decompressed natively via `DecompressionStream("gzip")` (auto-detects raw `\0asm` if a proxy decompresses on the fly):

| Asset | Before | After | Reduction |
|---|---:|---:|---:|
| `docs/index.html` | `10.29 MB` | **`151 KB`** | **`-98.5%`** |
| `docs/occt-import-js.wasm.gz` | *(inline base64)* | **`3.09 MB`** | **`-70.0%`** vs. original HTML |
| Repeat load (cached WASM) | `10.29 MB` | **`151 KB`** | **`-98.5%`** |

*(The `loadOcct()` loader keeps an inline `#occtWasm` fallback for air-gapped single-file builds.)*

## Features
- **Zero-Backend STEP Reader (WASM):** Reads `.STEP` geometry and bounds locally in the browser using `occt-import-js` (Chrome 80+, Edge 80+, Firefox 113+, Safari 16.4+).
- **Tool-Wear & Bit-Life Breakdown:** Tracks life used and wear cost per part (PKR baseline configurable to any currency).
- **Built-In Sample G-Code Program:** Instant test bracket (`100 × 60 × 12 mm`, aluminium) to explore quoting without uploading a file.
- **Privacy First:** Zero uploads, zero servers, zero tracking.

## Local Preview
Because the app fetches `./occt-import-js.wasm.gz`, serve `docs/` over HTTP instead of opening via `file://`:
```bash
cd docs
python -m http.server 8000
# Open http://localhost:8000
```

## Running Tests
```bash
python -m unittest discover -s tests -v
```

## Author & License
Authored by **Muhammad Zeeshan** ([GitHub](https://github.com/m-zeeshanbaitussalam)) · [MIT License](LICENSE)
