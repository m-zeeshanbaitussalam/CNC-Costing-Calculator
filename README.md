# CNC-Costing-Calculator

<p align="center"><img src="assets/social_preview.png" alt="CNC-Costing-Calculator banner" width="100%" /></p>

[![CI](https://github.com/m-zeeshanbaitussalam/CNC-Costing-Calculator/actions/workflows/ci.yml/badge.svg)](https://github.com/m-zeeshanbaitussalam/CNC-Costing-Calculator/actions/workflows/ci.yml)
[![Live App](https://img.shields.io/badge/Live%20WASM%20App-GitHub%20Pages-0ea5e9)](https://m-zeeshanbaitussalam.github.io/CNC-Costing-Calculator/)
[![License: MIT](https://img.shields.io/badge/License-MIT-blue.svg)](LICENSE)

**100% browser-based, offline-capable CNC Machining & Tool-Wear Costing Calculator** — single-file HTML embedding a client-side WASM CAD/geometry engine so part files never leave your computer.

**Live Web App:** https://m-zeeshanbaitussalam.github.io/CNC-Costing-Calculator/

## Features
- **Zero-Server WASM Engine:** Inspect parts, estimate run times, and price jobs right in the browser with no backend required.
- **Tool-Wear & Bit-Life Breakdown:** Tracks life used and wear cost per part (PKR baseline configurable to any currency).
- **Built-In Sample G-Code Program:** Instant test bracket (`100 × 60 × 12 mm`, aluminium) to explore quoting without uploading a file.
- **Fully Rebranded:** Standalone single-file architecture authored and rebranded for **Muhammad Zeeshan**.

## Local Preview
Open `docs/index.html` in Chrome, Edge, or Firefox (note: ~10 MB single file because the WASM kernel is bundled inline).

## Author & License
Authored by **Muhammad Zeeshan** · [MIT License](LICENSE)
