import 'dart:async';
import 'dart:io';
import 'package:flutter/material.dart';
import 'package:google_mobile_ads/google_mobile_ads.dart';
import 'ad_slot.dart';

class GoogleBannerAdapter implements SlotAdapter {
  @override
  Future<Object?> load(String placement) {
    final result = Completer<Object?>();
    final banner = BannerAd(
      adUnitId: Platform.isAndroid ? 'ca-app-pub-3940256099942544/6300978111' : 'ca-app-pub-3940256099942544/2934735716',
      size: AdSize.banner,
      request: const AdRequest(),
      listener: BannerAdListener(
        onAdLoaded: (ad) { if (!result.isCompleted) result.complete(ad); },
        onAdFailedToLoad: (ad, error) {
          ad.dispose();
          if (!result.isCompleted) result.complete(null);
        },
      ),
    );
    banner.load();
    return result.future;
  }
  @override
  Widget render(Object ad) => SizedBox(width: 320, height: 50, child: AdWidget(ad: ad as BannerAd));
  @override
  void dispose(Object ad) { (ad as BannerAd).dispose(); }
}

Future<bool> consent() async {
  final ready = Completer<bool>();
  ConsentInformation.instance.requestConsentInfoUpdate(ConsentRequestParameters(), () async {
    try {
      FormError? formError;
      await ConsentForm.loadAndShowConsentFormIfRequired((error) { formError = error; });
      final allowed = formError == null && await ConsentInformation.instance.canRequestAds();
      if (!ready.isCompleted) ready.complete(allowed);
    } catch (_) { if (!ready.isCompleted) ready.complete(false); }
  }, (error) { if (!ready.isCompleted) ready.complete(false); });
  return ready.future;
}

Future<void> main() async {
  WidgetsFlutterBinding.ensureInitialized();
  final allowed = await consent();
  if (allowed) await MobileAds.instance.initialize();
  runApp(MaterialApp(home: Scaffold(body: Center(child: Column(
    mainAxisSize: MainAxisSize.min,
    children: [Text(allowed ? 'Flutter test banner' : 'Ads unavailable'), AdSlot(adapter: GoogleBannerAdapter(), allowed: allowed)],
  )))));
}
