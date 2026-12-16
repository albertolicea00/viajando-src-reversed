# Security Analysis

**Viajando** (`cu.sitrans.viajando`) · 6.4.0 · version code 640

This review covers the [decoded manifest](../app/AndroidManifest.xml) and XML resources of the [documented APK](../README.md#target-metadata). Permission declarations alone do not establish runtime grants or data collection.

## Android permissions and document sharing

The manifest declares camera, external storage, notifications and connected-device foreground service permissions. The Flutter share and printing providers both declare `exported="false"` and `grantUriPermissions="true"`. Their path declarations are in the [sharing rules](../app/res/xml/flutter_share_file_paths.xml) and [printing rules](../app/res/xml/flutter_printing_file_paths.xml).

## Flutter analysis scope

The application element has no explicit backup, cleartext traffic or network security configuration attributes. The [Android launcher](../src/cu/sitrans/viajando/MainActivity.java) delegates to the Flutter embedding. The Java files alone cannot establish how compiled Dart code handles sessions, network requests or stored passenger data.

## Reporting concerns

For issues in the original client, contact the application operator privately. For repository corrections, reference the APK version and file path. Keep credentials, personal data and sensitive technical details out of public issues.
