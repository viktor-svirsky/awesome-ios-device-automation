# Troubleshooting real-device automation

Errors you are likely to meet when you build WebDriverAgent or install a test runner on a physical iPhone or iPad, and what to do about each. Every entry links to its source. Search this page for the text of your error.

New to running WebDriverAgent on a device? Start with [Getting started](getting-started.md).

## Signing and provisioning

### The app identifier "…" cannot be registered to your development team because it is not available

Bundle IDs are unique across all Apple developer teams, and another team has already registered the one you are building with. Most often it is WebDriverAgent's default, `com.facebook.WebDriverAgentRunner`, left unchanged.

Fix: build with a bundle ID that only you would choose, such as `com.yourname.wda.runner`, and keep it from then on, so Xcode can reuse its provisioning profile. Sources: [Appium's manual provisioning guide](https://github.com/appium/appium-xcuitest-driver/blob/master/docs/getting-started/provisioning-profile/full-manual-config.md), [Getting started](getting-started.md).

### A valid provisioning profile for this executable was not found (0xe8008015)

No valid provisioning profile was found for the app on this device. A common reason is a profile that doesn't include the device yet.

Fix: let Xcode register the device and refresh the profile. Add `-allowProvisioningUpdates -allowProvisioningDeviceRegistration` to the `xcodebuild` command, as in [Getting started](getting-started.md). Source: [xharness error knowledge base](https://github.com/dotnet/xharness/blob/main/src/Microsoft.DotNet.XHarness.Apple/ErrorKnowledgeBase.cs).

### No code signature found (0xe800801c)

The app you are installing isn't signed. Source: [xharness error knowledge base](https://github.com/dotnet/xharness/blob/main/src/Microsoft.DotNet.XHarness.Apple/ErrorKnowledgeBase.cs).

Fix: sign the build with your development team, for example by passing `DEVELOPMENT_TEAM=<TEAM_ID>` to `xcodebuild`.

### ApplicationVerificationFailed

The app was signed with an invalid provisioning profile. The failed install can leave app data on the device even though the app doesn't show up as installed. Source: [Appium XCUITest driver troubleshooting](https://github.com/appium/appium-xcuitest-driver/blob/master/docs/troubleshooting/index.md#leftover-application-data-on-real-devices).

Fix: re-sign with a valid profile. To clear leftover data, remove the app by its bundle ID, for example with Appium's `mobile: removeApp`.

### MismatchedApplicationIdentifierEntitlement

A copy of the app already on the device was signed with a different provisioning profile, for example from another team. Source: [Appium XCUITest driver troubleshooting](https://github.com/appium/appium-xcuitest-driver/blob/master/docs/troubleshooting/index.md#leftover-application-data-on-real-devices).

Fix: uninstall the existing app first, then install again. Uninstalling deletes that app's data; to keep it, sign the new build with the same team as the installed copy.

### xcodebuild fails with error code 65 on CI

Exit code 65 is `xcodebuild`'s general failure code, so read its log first: build, signing and test failures all return it. One CI-specific cause is that macOS stops a command-line agent from reading the development keys in the system keychain. Source: [Appium XCUITest driver troubleshooting](https://github.com/appium/appium-xcuitest-driver/blob/master/docs/troubleshooting/index.md#real-device-security-settings).

Fix: import the development key into a separate keychain that isn't the system keychain:

```sh
security create-keychain -p <keychain_password> MyKeychain.keychain
security import MyPrivateKey.p12 -t agg -k MyKeychain.keychain -P <p12_password> -A
```

With Appium, pass that keychain with the `appium:keychainPath` and `appium:keychainPassword` capabilities, and Appium unlocks it for the run. With plain `xcodebuild`, you also need to add the keychain to the search list and unlock it yourself.

## Launching and connecting

### The device is locked

The app can't launch while the device is locked. Fix: unlock the device and try again. For unattended runs, turn off Auto-Lock while tests run. Source: [xharness error knowledge base](https://github.com/dotnet/xharness/blob/main/src/Microsoft.DotNet.XHarness.Apple/ErrorKnowledgeBase.cs).

### WebDriverAgent says it is serving on 127.0.0.1

WebDriverAgent prints `127.0.0.1` when the device has no Wi-Fi IPv4 address, for example while it is on a cable only or is itself the hotspot. On iOS 17 or later you don't need iproxy on macOS: resolve the CoreDevice tunnel's address and use that instead.

```sh
dscacheutil -q host -a name <UDID>.coredevice.local
curl "http://[<that IPv6 address>]:8100/status"
```

Source: [Getting started](getting-started.md).

### Tools that worked before iOS 17 can't reach the device

iOS 17 moved developer services behind a tunnel, so a tool can fail even though the device shows up over USB. Use a tool with iOS 17+ support: go-ios needs `sudo ios tunnel start`; pymobiledevice3 sets up the tunnel itself, except for iOS 17.0 to 17.3 on Linux or Windows, which needs `sudo pymobiledevice3 remote tunneld`; and the Appium XCUITest driver uses a tunnel on iOS 18 and later once you start one with `sudo appium driver run xcuitest tunnel-creation`, and otherwise falls back to usbmux. Sources: [Choosing a tool](choosing-a-tool.md), [Appium RemoteXPC tunnels guide](https://github.com/appium/appium-xcuitest-driver/blob/master/docs/guides/remotexpc-tunnels-real-devices.md).

## While tests run

### Unable to update application state promptly / Failed to get screenshot within 15s

The device has stopped responding to XCTest. These lines appear in WebDriverAgent's device log.

Fix: restart the device, which is usually the only way out. Source: [Appium XCUITest driver troubleshooting](https://github.com/appium/appium-xcuitest-driver/blob/master/docs/troubleshooting/index.md#real-device-stops-responding).

### A command takes 60 seconds or more

This can be caused by a `testmanagerd` crash on the device: iOS waits for it to come back before it answers.

Fix: terminate the app under test once, or restart the device. Source: [Appium XCUITest driver troubleshooting](https://github.com/appium/appium-xcuitest-driver/blob/master/docs/troubleshooting/index.md#command-takes-60-seconds).

### Starting a session restarts my app

Creating a WebDriverAgent session with `bundleId` relaunches the app, and ending the session terminates it, because `forceAppLaunch` and `shouldTerminateApp` default to true.

Fix: pass `"forceAppLaunch": false` and `"shouldTerminateApp": false`. In Appium, `appium:noReset: true` turns both defaults off. Sources: [Getting started](getting-started.md), [Appium XCUITest capabilities](https://github.com/appium/appium-xcuitest-driver/blob/master/docs/reference/capabilities.md).

### A tap opened a different app

A notification banner can arrive between your screenshot and your tap, and a tap by coordinates then lands on the banner.

Fix: tap elements by accessibility ID instead of coordinates, which lowers the risk, and check `/wda/activeAppInfo` afterwards. Source: [Getting started](getting-started.md).

### Disconnecting from remote debugger (iOS 17)

Web Inspector began disconnecting frequently in iOS 17, which breaks web view and Safari automation.

Fix: try iOS 17.6 or later, which includes a possible fix from Apple. Source: [Appium XCUITest driver troubleshooting](https://github.com/appium/appium-xcuitest-driver/blob/master/docs/troubleshooting/index.md#frequent-disconnecting-from-remote-debugger-error-in-ios-17).

---

Hit an error that isn't here? [Share it](https://github.com/viktor-svirsky/awesome-ios-device-automation/issues/new?template=share-a-gotcha.yml) with the fix that worked.
