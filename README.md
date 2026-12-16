# Viajando Source (Reversed)

![Target Version](https://img.shields.io/badge/Target%20Version-6.4.0-blue?style=flat-square)
![Version Code](https://img.shields.io/badge/Version%20Code-640-informational?style=flat-square)
![Min SDK](https://img.shields.io/badge/Min%20SDK-21-orange?style=flat-square)
![Target SDK](https://img.shields.io/badge/Target%20SDK-35-green?style=flat-square)
![Last Update](https://img.shields.io/badge/Last%20Update-December%202026-lightgrey?style=flat-square)

<!-- 50 blocks; each full block = 2% (average of TODO tasks and source reconstruction) --> <!-- do not delete this progress-bar-->
<span style="white-space: nowrap;"><code>[███████████████████░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░░] 39%</code></span>

**Task-list progress: 2/7 completed (28%); 5 pending. Source reconstruction: 1/2 exact source links (50%).** Tasks have equal weight; overall bar averages task-list progress and exact main-package source links. This is not verified code coverage or a working-app percentage. Run `make progress` or `make inventory` to refresh it from [TODO.md](TODO.md) and `scripts/mapping-stats.sh`.

## Overview

Static analysis of the **Viajando** Android client for passenger transport and travel reservations. See [architecture and extraction limits](docs/architecture.md), [class mappings](mappings/classes.json) and [open work](TODO.md).

[MainActivity](src/cu/sitrans/viajando/MainActivity.java) contains no overrides. Its direct superclass is `Lu2/c;` in smali. The FlutterActivity logging tag in that class and the Flutter embedding metadata support the inferred superclass name in the Java reconstruction.

See the [security analysis](docs/security.md) for Android permissions, configuration and review limits.

## Target metadata

| Field | Value |
| :--- | :--- |
| APK | `Viajando - v6.4.0.apk` |
| Application ID | `cu.sitrans.viajando` |
| Version | 6.4.0 (640) |
| Minimum / target SDK | 21 / 35 |
| SHA-256 | `6f66dd740c5d99d670717ae03cd624d9aa19c644121b1439a803f035a288d129` |

## Project structure

- [src/](src/) contains raw JADX output for `cu/`. JADX reported 12 errors across the whole APK.
- [app/](app/) contains the decoded [manifest](app/AndroidManifest.xml), selected XML resources and [reviewed Java](app/src/main/java/). Reconstruction is partial and has no standalone Android build.
- Full resources and media stay local. Local inputs live in `.workspace/bin/`, disassembly in `smali/` and ZIP snapshots in `.workspace/archives/`.

## Reproduce and review

Use Python 3.9+, Make, JADX 1.5.6 and Apktool 3.0.3. Place the named APK in `.workspace/bin/`. Run `make verify` to compare its digest with the pinned metadata. Cross-check the package and SDK levels with Android SDK `aapt dump badging ".workspace/bin/Viajando - v6.4.0.apk"`.

`make decompile` stages a fresh extraction under `.workspace/` for comparison and populates missing local smali. Inspect jadx.log for incomplete methods. Run `make search-all Q=MainActivity` to search Java and smali, then `make inventory` to refresh the local review queue and progress bar.

## Legal notice

For interoperability research and documentation. Rights to the original application, assets and trademarks remain with their respective owners.

## Related RE Repositories

*Additional explorations, decompilations, and architectural analyses of Cuba's digital app and service ecosystem.*

| Repository | Package | Description |
| :--- | :--- | :--- |
| [transfermovil-src-reversed](https://github.com/albertolicea00/transfermovil-src-reversed) | `cu.etecsa.cubacel.tr.tm` | Reverse-engineered source code, resources, and protocol analysis for ETECSA Transfermóvil (mobile banking, MiTransfer wallet, USSD/SMS, and Boulevard e-commerce). |
| [enzona-src-reversed](https://github.com/albertolicea00/enzona-src-reversed) | `cu.xetid.apk.enzona` | Reverse-engineered source code, resources, and documentation for the XETID ENZONA payment platform and Boulevard / ENZONA-TPV interoperability. |
| [todus-src-reversed](https://github.com/albertolicea00/todus-src-reversed) | `cu.todus.android` | Reverse-engineered source code, resources, and documentation for the toDus instant messaging and collaborative platform. |
| [nauta-src-reversed](https://github.com/albertolicea00/nauta-src-reversed) | `cu.etecsa.enp_oficial` | Reverse-engineered source code, resources, and documentation for the official ETECSA Nauta captive portal and Wi-Fi client. |
| [bancuba-src-reversed](https://github.com/albertolicea00/bancuba-src-reversed) | `cu.bpa.bancuba` | Reverse-engineered source code, resources, and financial calculator analysis for the Banco Popular de Ahorro (BPA) BanCuba client. |
| [apklist-src-reversed](https://github.com/albertolicea00/apklist-src-reversed) | `cu.uci.android.apklis` | Reverse-engineered source code, resources, and documentation for the official Cuban Android app store client (Apklis). |
| [picta-src-reversed](https://github.com/albertolicea00/picta-src-reversed) | `cu.picta.android` | Reverse-engineered Android sources, resources and documentation for Picta (video, live radio and offline downloads). |
| [ticket-src-reversed](https://github.com/albertolicea00/ticket-src-reversed) | `cu.xetid.ticket` | Reverse-engineered Android sources, resources and documentation for Ticket (bookings, appointments and queue management). |
