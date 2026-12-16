# Viajando architecture

[MainActivity](../src/cu/sitrans/viajando/MainActivity.java) contains no overrides. Its direct superclass is `Lu2/c;` in smali. The FlutterActivity logging tag in that class and the Flutter embedding metadata support the inferred superclass name in the Java reconstruction.

The other Java file is generated R.java. Flutter bundles its asset index, fonts and images under [flutter_assets](../app/assets/flutter_assets/). The APK contains native libapp.so for arm64-v8a, armeabi-v7a and x86_64. Dart business logic is compiled into native code and is outside the Java inventory. The reconstructed launcher requires the Flutter Android embedding.

## Extraction limits

JADX 1.5.6 reported 12 errors across the entire APK, including dependencies. Only the 2 Java files under `cu/` are inventoried. Obfuscated collaborators outside this namespace remain in local JADX output and smali. Apktool 3.0.3 decoded the manifest and resources. Each DEX has its own directory under `smali/`.

The inventory matches relative Java paths, annotations and explicit class mappings. A match establishes identity only. Runtime behavior remains unverified.
