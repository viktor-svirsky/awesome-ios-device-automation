# Choosing a tool

What each tool in the [list](../README.md) needs to drive a **physical** iPhone or iPad. Every cell comes from the project's own README or docs, linked under [Sources](#sources). "Not stated" means the docs don't say, not that it doesn't work.

Checked on 2026-12-15. Open an issue or a pull request when something changes.

## At a glance

| Tool | Host OS | Xcode on the host | What drives the device | Interface | iOS 17+ | License |
| --- | --- | --- | --- | --- | --- | --- |
| [libimobiledevice](https://github.com/libimobiledevice/libimobiledevice) | macOS, Linux, Windows | No | Nothing; a developer image for screenshots | C library, CLI | Not stated | LGPL-2.1 |
| [pymobiledevice3](https://github.com/doronz88/pymobiledevice3) | macOS, Linux, Windows | No | Nothing | Python CLI and API; a browser screen viewer with touch on iOS 27+ | Yes, builds the tunnel itself | GPL-3.0 |
| [go-ios](https://github.com/danielpaulus/go-ios) | macOS, Linux, Windows | No | WebDriverAgent, only for UI control | CLI, Go module | Yes, `sudo ios tunnel start` | MIT |
| [idevice](https://github.com/jkcoxson/idevice) | Not stated | Not stated | An XCTest runner such as WebDriverAgent, only for UI control | Rust library, CLI, C and C++ bindings | Tunnel and RSD services, no version named | MIT |
| [idb](https://github.com/meta/idb) | macOS for the companion; the client runs anywhere | Yes, Xcode 26+ | Nothing documented | CLI, Python client, gRPC | Not stated | MIT |
| [Appium XCUITest driver](https://github.com/appium/appium-xcuitest-driver) | macOS; Linux and Windows for devices on iOS 18+ | Yes on macOS; no with a preinstalled WebDriverAgent | WebDriverAgent, built and installed for you on macOS | WebDriver server | Yes; tunnels on iOS 18+, a usbmux fallback below | Apache-2.0 |
| [facebook-wda](https://github.com/openatx/facebook-wda) | Anywhere Python runs | Only to start WebDriverAgent | WebDriverAgent, started by you | Python library | Not stated | MIT |
| [mobile-mcp](https://github.com/mobile-next/mobile-mcp) | macOS documented; built on mobilecli, which also runs on Linux and Windows | Command line tools | mobilecli's own on-device agent; WebDriverAgent with its legacy mode | MCP server | Not stated; mobilecli manages its own tunnels | Apache-2.0 (mobilecli is source-available) |
| [agent-device](https://github.com/callstack/agent-device) | macOS | Yes | Its own signed XCTest runner | CLI, MCP server, Node.js API | Not stated | MIT |
| [Appium MCP](https://github.com/appium/appium-mcp) | macOS | Yes | WebDriverAgent, signed by one of its tools | MCP server | Not stated | Apache-2.0 |
| [Midscene](https://github.com/web-infra-dev/midscene) | macOS | Yes | WebDriverAgent 7 or later, reached through iproxy | JavaScript SDK, YAML runner, GUI | Not stated | MIT |
| [mirroir-mcp](https://github.com/jfarcand/mirroir-mcp) | macOS 15 or later | Not stated | Nothing; it works through macOS iPhone Mirroring | MCP server, CLI, VNC viewer | Not stated | Apache-2.0 |
| [ESP32 iPhone Agent](https://github.com/onehumanbeing/esp32-iphone-agent) | None needed; its CLI is optional | No | An ESP32-S3 board plugged into the iPhone, and its iPhone app | iPhone app, CLI, MCP server | Yes, iOS 16.4+ | MIT |

## How to pick

- **CI on Linux.** go-ios or pymobiledevice3 handle the device and the iOS 17+ tunnel without a Mac. For UI control, go-ios installs and starts WebDriverAgent (`ios ui install wda` with a `.p12` certificate and a provisioning profile, then `ios runwda`). Appium also runs on Linux with a preinstalled WebDriverAgent, for devices on iOS 18 or later.
- **An AI agent on a Mac.** Appium MCP if you already use Appium; agent-device if you want one tool for iOS, Android and more; mobile-mcp, whose README has setup steps for the most MCP clients. To install nothing on the phone, mirroir-mcp works through macOS iPhone Mirroring.
- **No Mac.** pymobiledevice3 documents taps, drags and hardware buttons (`developer core-device hid tap`) from Linux or Windows, with Developer Mode on and no WebDriverAgent. With no computer at all, the ESP32 iPhone Agent sees the screen over AirPlay and taps as a USB or Bluetooth HID device.
- **Python scripts.** facebook-wda for taps and the element tree once WebDriverAgent is running; pymobiledevice3 for apps, logs, files, screenshots and raw HID input.
- **Just trying it out.** Follow [Getting started](getting-started.md): WebDriverAgent and `curl`, nothing else.

## Sources

- libimobiledevice: [README](https://github.com/libimobiledevice/libimobiledevice#readme)
- pymobiledevice3: [README](https://github.com/doronz88/pymobiledevice3#readme), [iOS 17+ tunnels](https://github.com/doronz88/pymobiledevice3/blob/master/docs/guides/ios17-tunnels.md), [CLI recipes, HID input](https://github.com/doronz88/pymobiledevice3/blob/master/docs/guides/cli-recipes.md#hid-input), [screen mirroring](https://github.com/doronz88/pymobiledevice3/blob/master/docs/guides/screen-mirroring.md)
- go-ios: [README](https://github.com/danielpaulus/go-ios#readme)
- idevice: [README](https://github.com/jkcoxson/idevice#readme)
- idb: [installation](https://github.com/meta/idb/blob/main/website/docs/idb/installation.mdx), [overview](https://github.com/meta/idb/blob/main/website/docs/idb/overview.mdx)
- Appium XCUITest driver: [system requirements](https://github.com/appium/appium-xcuitest-driver/blob/master/docs/getting-started/system-requirements.md), [non-macOS hosts](https://github.com/appium/appium-xcuitest-driver/blob/master/docs/guides/non-macos-hosts.md), [RemoteXPC tunnels](https://github.com/appium/appium-xcuitest-driver/blob/master/docs/guides/remotexpc-tunnels-real-devices.md)
- facebook-wda: [README](https://github.com/openatx/facebook-wda#readme)
- mobile-mcp: [README](https://github.com/mobile-next/mobile-mcp#readme), [mobilecli README](https://github.com/mobile-next/mobilecli#readme), [older iOS real-device wiki page](https://github.com/mobile-next/mobile-mcp/wiki/Getting-Started-with-iOS-Real-Device)
- agent-device: [installation](https://agent-device.dev/docs/installation)
- Appium MCP: [README](https://github.com/appium/appium-mcp#readme)
- Midscene: [iOS getting started](https://www.midscenejs.com/ios-getting-started)
- mirroir-mcp: [README](https://github.com/jfarcand/mirroir-mcp#readme)
- ESP32 iPhone Agent: [README](https://github.com/onehumanbeing/esp32-iphone-agent#readme)
