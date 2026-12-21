// Static fixture only. No SDK initialization or network requests.
const remoteAdEnabledKey = 'ads_enabled';
bool shouldShowAd(Map<String, bool> remoteConfig) => remoteConfig[remoteAdEnabledKey] ?? false;
