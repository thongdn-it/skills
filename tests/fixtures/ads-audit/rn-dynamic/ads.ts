// Static fixture only. This function does not contact Remote Config or an ad network.
type Config = { ads_enabled?: boolean; tier?: 'free' | 'pro' };
export const showAd = (config: Config) => config.ads_enabled === true && config.tier === 'free';
