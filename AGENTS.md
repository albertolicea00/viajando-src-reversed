# Repository guide

- Study Viajando (`cu.sitrans.viajando`). Keep raw JADX files in src/ and reviewed Java in app/src/main/java/.
- Read [architecture](docs/architecture.md) for scope, evidence and decompiler limits.
- [Flutter AOT analysis](docs/flutter-aot.md) records blutter output, obfuscation and disassembly limits, plugins and endpoints.
- [Security analysis](docs/security.md) documents Android permissions, configuration and review limits.
- Keep APKs, full JADX exports and smali archives local. Record class links in mappings/classes.json.
- Update TODO.md and run make inventory after reconstruction changes.
- Add dated CHANGELOG.md entries with APK filename and SHA-256. Link new docs here.
