# Flutter AOT analysis (`libapp.so`)

## Tooling

- [blutter](https://github.com/worawit/blutter) commit `4a60ac648bf448c5a7596437243bcd0b9376fdf0`, built locally on macOS (Homebrew `cmake`, `ninja`, `pkgconf`, `icu4c`, `capstone 5.0.9`).
- Input: `lib/arm64-v8a/libapp.so` and `libflutter.so` from `Viajando - v6.4.0.apk`.
- Detected by `extract_dart_info.py`: Dart `3.7.2`, snapshot hash `d91c0e6f35f0eb2e44124e8f42aa44a7`, flags `product no-code_comments dwarf_stack_traces_mode dedup_instructions no-tsan no-msan arm64 android compressed-pointers`.
- Output stays local in `.workspace/blutter-out/` (git-ignored).

## Results and limits

- The build uses `--obfuscate`: app library URLs and identifiers are renamed (`aAh`, `Vz`, `vac`, ...). Original Dart names are not in the binary. Only Flutter framework and `flutter_local_notifications` libraries keep readable paths.
- blutter completed without errors but emitted function bodies for only 1,715 functions (~49 KB of code); most functions report `size: -0x1`. The likely cause is `dwarf_stack_traces_mode` on Dart 3.7.2 (inference, not confirmed). The object pool (`pp.txt`, 85,250 lines) and object dump (`objs.txt`) are complete.
- Consequence: Dart source reconstruction is blocked until full disassembly is obtained. Any reconstructed code will use descriptive names, not original ones; strings, URLs and JSON keys remain exact.

## Registered Flutter plugins

From `io.flutter.plugins.GeneratedPluginRegistrant` (JADX): `android_id`, `android_intent_plus`, `device_info_plus`, `file_picker`, `flutter_local_notifications`, `flutter_plugin_android_lifecycle`, `mobile_scanner`, `package_info_plus`, `path_provider_android`, `printing`, `share_plus`, `shared_preferences_android`, `url_launcher_android`.

## Endpoints from the object pool

- OAuth2: `https://apim.viajando.transnet.cu/oauth2/token`.
- Gateway `https://gateway.viajando.transnet.cu`: `account/1.0/users`, `account/1.0//verifyWithBDAndFUC`, `user/1.0/{login,users}`, `availability/1.0.0/{agencies,localities}`, `reservation/1.0.0/{blockSeat,unblockSeats,insertClient,insertClients,vehiculoferry}`, `payment/1.0.0/orders`, `refund/1.0.0/{requestRefundPayByInvoice,requestRefundPayByTiket}`, `faq/1.0.0/{faqs/,sendQuestion,calendar?androidId=...}`, `setting/1.0.0/settings`, `errorapk/1.0/insertReport`.
- Alerts `https://r03.transnet.cu/ms-alerts/`: `alertplan/v1/{getAlertPlans,getAlertPlanByUser}`, `alertwatcher/v1/{addUserAlertWatcher,editUserAlertWatcher,getUserAlertWatchers}`, `notifications/v1/{getUserAlertNotificationsBox,getUserNotificationsBox}`, `payment/v1/{getPaymentMethods,insertPaymentOrder}`.
- Other: `https://download.viajando.transnet.cu/cert`, `https://apklis.cu/application/cu.sitrans.viajando`.
- The `faq/1.0.0/calendar` URL embeds a fixed `androidId=bade93e539712ab6` literal.
