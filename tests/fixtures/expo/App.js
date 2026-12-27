import React, { useEffect, useState } from 'react';
import { View, Text } from 'react-native';
import mobileAds, { AdsConsent, BannerAd, BannerAdSize, TestIds } from 'react-native-google-mobile-ads';
export default function App() {
 const [ready,setReady] = useState(false);
 const [status,setStatus] = useState('Checking consent');
 useEffect(() => { let mounted = true; (async () => {
  try {
   const consent = await AdsConsent.gatherConsent();
   if (!mounted) return;
   if (!consent.canRequestAds) { setStatus('Ads not authorized'); return; }
   await mobileAds().initialize();
   if (mounted) { setReady(true); setStatus('Test SDK initialized'); }
  } catch (error) { if (mounted) setStatus(String(error)); }
 })(); return () => { mounted = false; }; }, []);
 return <View style={{flex:1,justifyContent:'center',alignItems:'center'}}><Text>{status}</Text>{ready && <BannerAd unitId={TestIds.BANNER} size={BannerAdSize.BANNER} onAdLoaded={() => setStatus('Test banner loaded')} onAdFailedToLoad={e => setStatus(String(e))} />}</View>;
}
