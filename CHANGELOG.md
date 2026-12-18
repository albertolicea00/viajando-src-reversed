# Changelog

## 2026-12-18 — Viajando - v6.4.0.apk — SHA-256: `6f66dd740c5d99d670717ae03cd624d9aa19c644121b1439a803f035a288d129`

- Ran blutter on arm64 `libapp.so` (Dart 3.7.2, obfuscated); only ~49 KB of function bodies disassembled. Documented plugins, endpoints and limits in `docs/flutter-aot.md`.

## 2026-12-16 — Viajando - v6.4.0.apk — SHA-256: `6f66dd740c5d99d670717ae03cd624d9aa19c644121b1439a803f035a288d129`

- Added the security analysis and linked it from the project overview.
- Extracted 2 application Java files, manifest, resources and assets. Archived local smali.
- Documented Android entry points and mapped 1 initial Java reconstructions.
- Added verification, search, progress and inventory tooling and cross-repository links.
- Excluded local analysis outputs, signing files and compiled artifacts from Git.
- Limited tracked resources to base Android XML and selected text assets. Full decoded resources remain local.
