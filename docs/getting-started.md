# Getting started: drive a real iPhone over HTTP

This walkthrough gets [WebDriverAgent](https://github.com/appium/appium-ios/tree/main/packages/webdriveragent) running on a physical iPhone or iPad and drives it with `curl`. Many tools in the [list](../README.md) do this under the hood, so it is the quickest way to see what they need and where they break.

You need a Mac with Xcode, the device, and a cable for the first run. The HTTP steps work the same on a simulator, which is a cheap way to try them first.

## 1. Prepare the device

1. Connect the device to the Mac, unlock it and tap **Trust**.
2. Turn on Developer Mode: Settings → Privacy & Security → Developer Mode ([Apple's guide](https://developer.apple.com/documentation/xcode/enabling-developer-mode-on-a-device)). The switch only appears once you have started pairing the device with a Mac, or paired it before. Tap **Restart** in the alert; after the restart, swipe up, tap **Enable** and enter your passcode.
3. Turn on UI automation: Settings → Developer → **Enable UI Automation**. Without it, WebDriverAgent can't drive the screen.
4. In Xcode → Settings → Accounts, add your Apple ID. A free account works, with limits: 3 apps per device and builds that expire after 7 days.

Find the device's UDID:

```sh
xcrun xctrace list devices
```

Under `== Devices ==`, find your device's line (the first line is the Mac itself). The UDID is the last ID in parentheses on it, such as `00008120-…`.

## 2. Get and run WebDriverAgent

WebDriverAgent now lives in Appium's iOS monorepo. A sparse clone fetches only that package:

```sh
git clone --depth 1 --filter=blob:none --sparse https://github.com/appium/appium-ios.git
cd appium-ios
git sparse-checkout set packages/webdriveragent
cd packages/webdriveragent
```

Build and start it on the device. You need:

- **Your team ID**, 10 characters. Paid accounts show it at developer.apple.com → Account → Membership. For any account, once Xcode has made your development certificate, it is the `OU` in `security find-certificate -c "Apple Development" -p | openssl x509 -noout -subject`.
- **A bundle ID nobody else has used.** Bundle IDs are global, so a sample ID such as `com.example.wda.runner` is likely taken already. Use something like `com.yourname.wda.runner`.

```sh
xcodebuild test \
  -project WebDriverAgent.xcodeproj \
  -scheme WebDriverAgentRunner \
  -destination "id=<UDID>" \
  -allowProvisioningUpdates \
  -allowProvisioningDeviceRegistration \
  DEVELOPMENT_TEAM=<TEAM_ID> \
  CODE_SIGN_STYLE=Automatic \
  PRODUCT_BUNDLE_IDENTIFIER=com.yourname.wda.runner
```

`-allowProvisioningDeviceRegistration` lets Xcode register a device your team hasn't seen before.

The command blocks while WebDriverAgent runs. Leave it running and wait for this line in its output:

```
ServerURLHere->http://192.168.1.20:8100<-ServerURLHere
```

With a free account, the first launch fails until you trust the certificate on the device: Settings → General → VPN & Device Management → your Apple ID → Trust. Then run the command again.

Keep the bundle ID the same from now on. A new one needs new provisioning, and with a free team, another of its 3 app slots.

## 3. Reach the server

If the line shows the device's Wi-Fi address and the Mac can reach it, use it as is:

```sh
WDA=http://192.168.1.20:8100
```

WebDriverAgent prints `127.0.0.1` when the device has no Wi-Fi IPv4 address. In that case, or when the Wi-Fi address isn't reachable from the Mac, on iOS 17 or later you don't need iproxy on macOS: Xcode keeps a tunnel to each paired device, and its name resolves to an IPv6 address:

```sh
dscacheutil -q host -a name <UDID>.coredevice.local
WDA="http://[<ipv6_address from above>]:8100"
```

The address changes between WebDriverAgent launches, so resolve it again each time.

Check that it answers:

```sh
curl -s "$WDA/status"
```

## 4. Drive the device

Open a session. Without `bundleId` it attaches to whatever is on screen:

```sh
SID=$(curl -s -X POST "$WDA/session" -H 'Content-Type: application/json' \
  -d '{"capabilities":{"alwaysMatch":{}}}' | python3 -c 'import json,sys; print(json.load(sys.stdin)["sessionId"])')
```

To start with a specific app, pass `bundleId`. WebDriverAgent kills and relaunches the app if it is already running, unless you also pass `"forceAppLaunch": false`, and it terminates the app when the session ends, unless you pass `"shouldTerminateApp": false`. A new session replaces the old one, so take its ID again:

```sh
SID=$(curl -s -X POST "$WDA/session" -H 'Content-Type: application/json' \
  -d '{"capabilities":{"alwaysMatch":{"bundleId":"com.apple.Preferences","forceAppLaunch":false,"shouldTerminateApp":false}}}' \
  | python3 -c 'import json,sys; print(json.load(sys.stdin)["sessionId"])')
```

Look at the screen and its accessibility tree:

```sh
curl -s "$WDA/screenshot" | python3 -c 'import base64,json,sys; sys.stdout.buffer.write(base64.b64decode(json.load(sys.stdin)["value"]))' > screen.png
curl -s "$WDA/source" | python3 -c 'import json,sys; print(json.load(sys.stdin)["value"])' | less
```

Find an element by accessibility ID and tap it. `General` is the Settings row's label on an English-language device; if the lookup fails, the Python line prints a `KeyError` and the WebDriverAgent error is in the raw response:

```sh
EID=$(curl -s -X POST "$WDA/session/$SID/element" -H 'Content-Type: application/json' \
  -d '{"using":"accessibility id","value":"General"}' | python3 -c 'import json,sys; print(json.load(sys.stdin)["value"]["ELEMENT"])')
curl -s -X POST "$WDA/session/$SID/element/$EID/click"
```

Check which app is in front before trusting the next step. A notification banner can steal a tap:

```sh
curl -s "$WDA/wda/activeAppInfo"
```

Bring an app forward without relaunching it, or go to the home screen:

```sh
curl -s -X POST "$WDA/session/$SID/wda/apps/activate" -H 'Content-Type: application/json' -d '{"bundleId":"com.apple.Preferences"}'
curl -s -X POST "$WDA/wda/homescreen"
```

## 5. Next steps

- **Skip `xcodebuild`.** [go-ios](https://github.com/danielpaulus/go-ios) can sign and install WebDriverAgent and start it, on Linux too, given a signing certificate (`.p12`) and a provisioning profile: `ios ui install wda --p12file=<file> --profile=<file>`, then `ios runwda`. On iOS 17 and later, start its tunnel first with `sudo ios tunnel start`.
- **Use a client instead of `curl`.** [facebook-wda](https://github.com/openatx/facebook-wda) for Python scripts, or [Appium](https://github.com/appium/appium) with the [XCUITest driver](https://github.com/appium/appium-xcuitest-driver), which builds, signs and starts WebDriverAgent for you.
- **Hand it to an agent.** [mobile-mcp](https://github.com/mobile-next/mobile-mcp), [agent-device](https://github.com/callstack/agent-device) and [Appium MCP](https://github.com/appium/appium-mcp) give an AI agent the same abilities as MCP tools.
- **Run it in CI.** A self-hosted macOS runner with the device attached works. Use a paid team so the WebDriverAgent build doesn't expire after 7 days, and resolve the tunnel address at the start of each job.
