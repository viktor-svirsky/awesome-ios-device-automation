<h1>Awesome iOS Device Automation <a href="https://awesome.re"><img src="https://awesome.re/badge.svg" alt="Awesome"></a></h1>

> Open-source tools for driving real iPhones and iPads from tests, CI and AI agents.

Simulators are easy to script. Real devices are not: they need signing, pairing, a tunnel on iOS 17 and later, and a test runner on the device itself. This list covers only tools that work on physical devices and says why each one is here. An audit on every change and every week catches projects that were archived, moved or abandoned.

## Contents

- [Guides](#guides)
- [UI automation](#ui-automation)
- [Device control libraries and CLIs](#device-control-libraries-and-clis)
- [Connection plumbing](#connection-plumbing)
- [AI agents and MCP servers](#ai-agents-and-mcp-servers)
- [Client libraries](#client-libraries)
- [Device farms and test runners](#device-farms-and-test-runners)
- [Performance and debugging](#performance-and-debugging)
- [Documentation](#documentation)
- [Real-device gotchas](#real-device-gotchas)
- [Not for real iOS devices](#not-for-real-ios-devices)

## Guides

- [Getting started](https://github.com/viktor-svirsky/awesome-ios-device-automation/blob/main/docs/getting-started.md) - Drive a real iPhone with nothing but WebDriverAgent and `curl`, from Developer Mode to the first tap.
- [Choosing a tool](https://github.com/viktor-svirsky/awesome-ios-device-automation/blob/main/docs/choosing-a-tool.md) - What each tool needs: host OS, Xcode, what runs on the device, and iOS 17+ support.
- [Troubleshooting](https://github.com/viktor-svirsky/awesome-ios-device-automation/blob/main/docs/troubleshooting.md) - Common signing, install and connection errors on real devices, with fixes and sources.

## UI automation

- [WebDriverAgent](https://github.com/appium/appium-ios/tree/main/packages/webdriveragent) - XCTest-based server that runs on the device and exposes taps, swipes, typing and the accessibility tree over HTTP; many of the tools below build on it. Now developed in Appium's iOS monorepo.
- [Appium](https://github.com/appium/appium) - The WebDriver server that most cross-platform mobile test suites run against.
- [Appium XCUITest driver](https://github.com/appium/appium-xcuitest-driver) - Appium's iOS driver; installs and manages WebDriverAgent for you and has the most complete real-device setup guide.
- [EarlGrey 2](https://github.com/google/EarlGrey/tree/earlgrey2) - Google's UI testing framework; it synchronizes with the app's run loop and network, so tests need fewer sleeps.
- [KIF](https://github.com/kif-framework/KIF) - In-process UI tests driven through the accessibility layer; runs as an ordinary XCTest bundle, so it works wherever XCTest does.
- [Appium Inspector](https://github.com/appium/appium-inspector) - GUI for browsing a running app's element tree and trying locators, on any device an Appium session can reach.

## Device control libraries and CLIs

- [libimobiledevice](https://github.com/libimobiledevice/libimobiledevice) - The original cross-platform C library and tools for talking to iOS devices without Xcode.
- [pymobiledevice3](https://github.com/doronz88/pymobiledevice3) - Pure Python implementation of the device services, with iOS 17+ tunnels, developer image mounting, syslog, screenshots and HID taps on macOS, Linux and Windows; on iOS 27 and later it also mirrors and controls the screen in a browser.
- [go-ios](https://github.com/danielpaulus/go-ios) - Single Go binary that installs apps, runs XCTest and WebDriverAgent, and starts the iOS 17+ tunnel on any OS.
- [idevice](https://github.com/jkcoxson/idevice) - Rust library for the same device services, with C and C++ bindings.
- [idb](https://github.com/meta/idb) - Meta's CLI and gRPC companion for automating simulators and devices from macOS.

## Connection plumbing

- [usbmuxd](https://github.com/libimobiledevice/usbmuxd) - Open-source daemon that multiplexes TCP connections to devices over USB, for Linux hosts.
- [netmuxd](https://github.com/jkcoxson/netmuxd) - A usbmuxd reimplementation that also reaches devices over the network, useful for headless Linux runners.
- [usbmuxd2](https://github.com/tihmstar/usbmuxd2) - C++ rewrite of usbmuxd with Wi-Fi device support.

## AI agents and MCP servers

- [mobile-mcp](https://github.com/mobile-next/mobile-mcp) - MCP server that lets an agent see the screen and act on iOS and Android, simulators and real devices alike.
- [agent-device](https://github.com/callstack/agent-device) - CLI, MCP server and Node.js API from Callstack for agents to drive and verify apps on physical devices, locally or in CI.
- [Appium MCP](https://github.com/appium/appium-mcp) - Appium's MCP server; one tool downloads and signs WebDriverAgent for a real iPhone.
- [Midscene](https://github.com/web-infra-dev/midscene) - Vision-driven automation that describes steps in natural language; drives iOS devices through WebDriverAgent.
- [mirroir-mcp](https://github.com/jfarcand/mirroir-mcp) - MCP server that drives a real iPhone through macOS iPhone Mirroring (macOS 15 or later), with nothing installed on the phone.
- [ESP32 iPhone Agent](https://github.com/onehumanbeing/esp32-iphone-agent) - A $7 ESP32-S3 board sees the screen over AirPlay and taps as a USB or Bluetooth HID device, so a vision model can use an iPhone with no Mac, developer account or WebDriverAgent.

## Client libraries

- [facebook-wda](https://github.com/openatx/facebook-wda) - Python client for WebDriverAgent, for scripts that don't need the whole Appium stack.
- [Appium Python client](https://github.com/appium/python-client) - Official Python client for Appium servers.
- [Appium Java client](https://github.com/appium/java-client) - Official Java client for Appium servers; `IOSDriver` drives devices through the XCUITest driver.

## Device farms and test runners

- [GADS](https://github.com/shamanec/GADS) - Self-hosted device farm for remote control and Appium runs on real iOS and Android devices, built on go-ios.
- [mcloud](https://github.com/zebrunner/mcloud) - Self-hosted device farm for Appium tests and remote manual access to physical iOS and Android devices.
- [xctestrunner](https://github.com/google/xctestrunner) - Runs prebuilt XCTest and XCUITest bundles on a simulator or a real device, without the Xcode project.
- [maestro-runner](https://github.com/devicelab-dev/maestro-runner) - Runs Maestro YAML flows on physical iPhones through WebDriverAgent, which Maestro itself doesn't support yet.
- [Appium device farm](https://github.com/AppiumTestDistribution/appium-device-farm) - Appium plugin that pools the real iOS and Android devices attached to one or more hosts and gives each session a free one; version 12 removed its manual remote control.

## Performance and debugging

- [py-ios-device](https://github.com/YueChen-C/py-ios-device) - Reads CPU, GPU, memory, FPS and network metrics from a real device through the Instruments protocol.
- [ios-webkit-debug-proxy](https://github.com/google/ios-webkit-debug-proxy) - Exposes Safari and web views on a device over the WebKit remote debugging protocol, for testing hybrid apps.

## Documentation

- [XCUIAutomation](https://developer.apple.com/documentation/xcuiautomation) - Apple's UI automation API that WebDriverAgent and every XCUITest runner build on.
- [Enabling Developer Mode on a device](https://developer.apple.com/documentation/xcode/enabling-developer-mode-on-a-device) - Required since iOS 16 before a device runs any development build or test runner.
- [Running tests and interpreting results](https://developer.apple.com/documentation/xcode/running-tests-and-interpreting-results) - How Xcode and `xcodebuild` run tests on devices.
- [Appium device setup](https://appium.github.io/appium-xcuitest-driver/latest/getting-started/device-setup/) - What a physical device needs before WebDriverAgent can drive it, including Developer Mode and UI automation.
- [Appium provisioning profiles](https://appium.github.io/appium-xcuitest-driver/latest/getting-started/provisioning-profile/) - The clearest guide to signing WebDriverAgent for a physical device.

## Real-device gotchas

Lessons that the tools' docs tend to leave out.

**iOS 17 and later need a tunnel for developer services.** Screenshots, app launching, test runs and the like moved behind RemoteXPC over a network tunnel. Tools without iOS 17 support fail on new devices even when USB is fine. With go-ios, run `sudo ios tunnel start`; pymobiledevice3 sets one up for each command.

**Free Apple IDs are limited.** A free team can have only 3 apps installed per device and its builds expire after 7 days, and WebDriverAgent counts as one app. Use a paid team for anything long-running.

**Turn on Enable UI Automation.** Besides Developer Mode, a device needs Settings → Developer → Enable UI Automation before WebDriverAgent can drive it; Appium's device setup guide, listed above, covers it.

**Developer services need the developer disk image.** Screenshots, location simulation and process monitoring fail until it is mounted; Xcode does it when the device is first used for development, and `pymobiledevice3 mounter auto-mount` does it without Xcode.

**Pick a unique bundle ID, then keep it.** Bundle IDs are global, so a sample ID copied from a guide is often already registered to someone else's team. Changing WebDriverAgent's bundle ID later forces new provisioning; reuse one your team already has a profile for.

**On macOS with iOS 17 or later, WebDriverAgent is reachable without iproxy.** WebDriverAgent logs `127.0.0.1:8100` when the device has no Wi-Fi IPv4 address. It is still reachable, as it is when its Wi-Fi address isn't, through Xcode's CoreDevice tunnel: resolve `<UDID>.coredevice.local` (for example with `dscacheutil -q host -a name`) and use that IPv6 address with port 8100.

**Starting a WebDriverAgent session with `bundleId` relaunches the app.** A running app is killed and started again, which drops whatever state it had, and ending the session terminates it. Pass `"forceAppLaunch": false` and `"shouldTerminateApp": false` with it, or open the session without `bundleId` and bring the app forward with `POST /session/<id>/wda/apps/activate`. Through Appium, `appium:noReset: true` turns both defaults off.

**Tap by accessibility ID, not by coordinates.** A notification banner can arrive between your screenshot and your tap and open another app. Find elements by accessibility ID and check the active app after each step.

## Not for real iOS devices

Popular tools that people often expect to work on physical iPhones, but don't yet. Each one says so in its README.

- [Maestro](https://github.com/mobile-dev-inc/Maestro) - Flows run on the iOS Simulator; physical iOS devices are not yet supported. maestro-runner, listed above, runs the same flows on devices.
- [Detox](https://github.com/wix/Detox) - Runs on Android devices, but on iOS only in the Simulator.
- [mobile-use](https://github.com/minitap-ai/mobile-use) - AI agent for phones; supports physical Android devices but not yet physical iPhones.

## Contributing

Suggestions are welcome: [suggest a tool](https://github.com/viktor-svirsky/awesome-ios-device-automation/issues/new?template=suggest-a-tool.yml) or [share a gotcha](https://github.com/viktor-svirsky/awesome-ios-device-automation/issues/new?template=share-a-gotcha.yml). Read the [contribution guidelines](CONTRIBUTING.md) first.
