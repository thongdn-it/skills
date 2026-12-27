# Mobile SDK smoke tests

These manual smoke tests use Google sample app IDs and test ad units only.
Run in a disposable project outside the repository. They require a working
Android emulator or iOS simulator and the corresponding native toolchain.
No production account is required.

## Flutter

1. Create a Flutter project with `flutter create --platforms=android,ios
   --project-name ads_flutter_validation <temporary-directory>`.
2. In that directory run `flutter pub add google_mobile_ads`.
3. Copy `skills/ads-audit/assets/templates/flutter/ad_slot.dart` from the
   repository to `lib/ad_slot.dart` and this directory's `flutter/sdk_main.dart`
   to `lib/main.dart`.
4. Add Android application metadata named
   `com.google.android.gms.ads.APPLICATION_ID` with value
   `ca-app-pub-3940256099942544~3347511713` inside the application element of
   `android/app/src/main/AndroidManifest.xml`. Add `GADApplicationIdentifier`
   with value `ca-app-pub-3940256099942544~1458002511` to
   `ios/Runner/Info.plist`.
5. Run `flutter analyze`, then `flutter run -d <device-id>` on each platform.
   Check that the test banner appears. The fixture uses the repository slot
   and checks consent before initializing the SDK.

## Expo

1. Create a disposable blank Expo project with `npx create-expo-app
   <temporary-directory> --template blank`.
2. Run `npx expo install react-native-google-mobile-ads`. Configure its Expo
   plugin in app.json with `androidAppId` set to
   `ca-app-pub-3940256099942544~3347511713` and `iosAppId` set to
   `ca-app-pub-3940256099942544~1458002511`.
3. Copy this directory's `expo/App.js` to the project root.
4. Run `npx expo run:android --device <device-id>` or
   `npx expo run:ios --device <device-id>`. Verify the test banner and
   `Test banner loaded` label. A development build is required.

These checks do not establish production fill, regional consent behavior,
approval, revenue, or mediation compatibility. Use the network's official
setup instructions and test consent configurations for the target markets.
