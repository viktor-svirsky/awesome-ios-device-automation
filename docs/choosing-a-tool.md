# Choosing a tool

What each tool in the [list](../README.md) needs to drive a **physical** iPhone or iPad. Every cell comes from the project's own README or docs, linked under [Sources](#sources). "Not stated" means the docs don't say, not that it doesn't work.

Checked on 2026-12-16. Open an issue or a pull request when something changes.

## At a glance

| Tool | Host OS | Xcode on the host | Runs on the device | Interface | iOS 17+ | License |
| --- | --- | --- | --- | --- | --- | --- |
| [libimobiledevice](https://github.com/libimobiledevice/libimobiledevice) | macOS, Linux, Windows | No | Nothing; a developer image for screenshots | C library, CLI | Not stated | LGPL-2.1 |
| [pymobiledevice3](https://github.com/doronz88/pymobiledevice3) | macOS, Linux, Windows | No | Nothing | Python CLI and API | Yes, builds the tunnel itself | GPL-3.0 |
| [go-ios](https://github.com/danielpaulus/go-ios) | macOS, Linux, Windows | No | WebDriverAgent, only for UI control | CLI, Go module | Yes, `sudo ios tunnel start` | MIT |
| [idevice](https://github.com/jkcoxson/idevice) | Not stated | No | An XCTest runner such as WebDriverAgent, only for UI control | Rust library, CLI, C and C++ bindings | Tunnel and RSD services, no version named | MIT |
| [idb](https://github.com/meta/idb) | macOS for the companion; the client runs anywhere | Yes, Xcode 26+ | Nothing documented | CLI, Python client, gRPC | Not stated | MIT |
| [Appium XCUITest driver](https://github.com/appium/appium-xcuitest-driver) | macOS; Linux and Windows with limits | Yes on macOS; no with a preinstalled WebDriverAgent | WebDriverAgent, built and installed for you on macOS | WebDriver server | Yes; tunnels on iOS 18+, a usbmux fallback below | Apache-2.0 |
| [facebook-wda](https://github.com/openatx/facebook-wda) | Anywhere Python runs | Only to start WebDriverAgent | WebDriverAgent, started by you | Python library | Not stated | MIT |
| [mobile-mcp](https://github.com/mobile-next/mobile-mcp) | macOS | Yes | WebDriverAgent, plus go-ios for the tunnel | MCP server | Not stated; uses the go-ios tunnel | Apache-2.0 |
| [agent-device](https://github.com/callstack/agent-device) | macOS | Yes | Its own signed XCTest runner | CLI, MCP server, Node.js API | Not stated | MIT |
| [Appium MCP](https://github.com/appium/appium-mcp) | macOS | Yes | WebDriverAgent, signed by one of its tools | MCP server | Not stated | Apache-2.0 |
| [Midscene](https://github.com/web-infra-dev/midscene) | macOS | Yes | WebDriverAgent 7 or later, plus iproxy | JavaScript SDK, YAML runner, GUI | Not stated | MIT |
| [ESP32 iPhone Agent](https://github.com/onehumanbeing/esp32-iphone-agent) | None needed; its CLI is optional | No | An ESP32-S3 board and its iPhone app | iPhone app, CLI, MCP server | Yes, iOS 16.4+ | MIT |

## How to pick

- **CI on Linux.** go-ios or pymobiledevice3 handle the device and the iOS 17+ tunnel without a Mac. For UI control, install WebDriverAgent with go-ios (`ios ui install`, then `ios runwda`). Appium also runs on Linux with a preinstalled WebDriverAgent, best on iOS 18 and later.
- **An AI agent on a Mac.** Appium MCP if you already use Appium; agent-device if you want one tool for iOS, Android and more; mobile-mcp, whose README has setup steps for the most MCP clients.
- **No Mac and no developer account.** The ESP32 iPhone Agent is the only option here: it sees the screen over AirPlay and taps as a USB or Bluetooth HID device.
- **Python scripts.** facebook-wda for taps and the element tree once WebDriverAgent is running; pymobiledevice3 for everything else (apps, logs, files, screenshots).
- **Just trying it out.** Follow [Getting started](getting-started.md): WebDriverAgent and `curl`, nothing else.

## Sources

- libimobiledevice: [README](https://github.com/libimobiledevice/libimobiledevice#readme)
- pymobiledevice3: [README](https://github.com/doronz88/pymobiledevice3#readme), [iOS 17+ tunnels](https://github.com/doronz88/pymobiledevice3/blob/master/docs/guides/ios17-tunnels.md)
- go-ios: [README](https://github.com/danielpaulus/go-ios#readme)
- idevice: [README](https://github.com/jkcoxson/idevice#readme)
- idb: [installation](https://github.com/meta/idb/blob/main/website/docs/idb/installation.mdx), [overview](https://github.com/meta/idb/blob/main/website/docs/idb/overview.mdx)
- Appium XCUITest driver: [system requirements](https://github.com/appium/appium-xcuitest-driver/blob/master/docs/getting-started/system-requirements.md), [non-macOS hosts](https://github.com/appium/appium-xcuitest-driver/blob/master/docs/guides/non-macos-hosts.md), [RemoteXPC tunnels](https://github.com/appium/appium-xcuitest-driver/blob/master/docs/guides/remotexpc-tunnels-real-devices.md)
- facebook-wda: [README](https://github.com/openatx/facebook-wda#readme)
- mobile-mcp: [README](https://github.com/mobile-next/mobile-mcp#readme), [iOS real-device wiki page](https://github.com/mobile-next/mobile-mcp/wiki/Getting-Started-with-iOS-Real-Device)
- agent-device: [installation](https://agent-device.dev/docs/installation)
- Appium MCP: [README](https://github.com/appium/appium-mcp#readme)
- Midscene: [iOS getting started](https://www.midscenejs.com/ios-getting-started)
- ESP32 iPhone Agent: [README](https://github.com/onehumanbeing/esp32-iphone-agent#readme)
