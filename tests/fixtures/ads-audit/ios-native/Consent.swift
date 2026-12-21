// Static fixture only. Never request permission or load an SDK.
import AppTrackingTransparency
func requestPermissionForExample() {
    ATTrackingManager.requestTrackingAuthorization { _ in }
}
