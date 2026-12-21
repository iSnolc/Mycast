<img align="center" src="mycast/assets/icon.png" alt="Mycast icon" width="128"/>

# Mycast

[![build](https://github.com/iSnolc/Mycast/actions/workflows/build-mycast.yaml/badge.svg?branch=main)](https://github.com/iSnolc/Mycast/actions/workflows/build-mycast.yaml)
[![release](https://img.shields.io/github/v/release/iSnolc/Mycast)](https://github.com/iSnolc/Mycast/releases/latest)
[![downloads](https://img.shields.io/github/downloads/iSnolc/Mycast/total)](https://github.com/iSnolc/Mycast/releases/latest)
[![upstream](https://img.shields.io/badge/upstream-xfangfang%2FMacast-blue)](https://github.com/xfangfang/Macast)



[中文说明](README_ZH.md)

Mycast is a cross-platform menu-bar application based on [xfangfang/Macast](https://github.com/xfangfang/Macast), allowing you to cast videos, pictures, and music from your phone to your computer using DLNA. This fork adds built-in VLC and Windows PotPlayer renderers alongside MPV.


## Installation

- ### MacOS || Windows || Debian

  Download the latest [Mycast release](https://github.com/iSnolc/Mycast/releases/latest).

  Upstream releases are available at [xfangfang/Macast](https://github.com/xfangfang/Macast/releases).

- ### Install the Python package from a checkout

  Run `python -m pip install .` from the Mycast repository, then start `mycast-gui` or `mycast-cli`.

- ### Build from source

  See [Development](docs/Development.md) and [Mycast GitHub Actions](https://github.com/iSnolc/Mycast/actions/workflows/build-mycast.yaml). Pushes to `main` and pull requests run cross-platform builds. To publish a release, update `mycast/.version` and push the matching tag, such as `v0.8.2`. CI builds the packages and publishes a GitHub Release.


## Usage

- **For ordinary users**  
After opening Mycast, a small icon appears in the **menubar** / **taskbar** / **desktop panel**, then you can push your media files from a local DLNA client to your computer.

On first launch, Mycast copies settings and installed plugins from a previous installation into the Mycast configuration folder. You can open this folder from **Setting → Open Config Directory**.

- **For advanced users**  
  1. MPV, VLC, and PotPlayer on Windows are built-in renderers and can be selected from **Renderers** in the tray menu without installing a player plugin. Mycast attempts to detect installed players automatically. If needed, add `MPVPath`, `VLCPath`, or `PotPlayerPath` to the existing JSON in **Advanced Setting → Setting** with the executable path.
  For more information about upstream plugins, see the [upstream third-party player FAQ](https://github.com/xfangfang/Macast/wiki/FAQ#how-to-use-third-party-player-plug-in).
  2. VLC and PotPlayer are launched as external players and do not share a unified control interface with Mycast. Pause, seeking, volume, and playback status may not stay synchronized with the casting device; use the MPV renderer for full DLNA control.
  3. You can still load [Macast-plugins](https://github.com/xfangfang/Macast-plugins) for other players such as IINA or custom DLNA protocols. See: [third-party player plugin FAQ](https://github.com/xfangfang/Macast/wiki/FAQ#how-to-use-third-party-player-plug-in).
  4. You can modify the shortcut keys or configuration of the default MPV player; see: [#how-to-set-personal-configurations-to-mpv](https://github.com/xfangfang/Macast/wiki/FAQ#how-to-set-personal-configurations-to-mpv)

- **For developer**  
You can use a few lines of code to add support for other players like IINA and PotPlayer or even add additional features, like downloading media files while playing videos.  
Tutorials and examples are shown in: [Macast/wiki/Custom-Renderer](https://github.com/xfangfang/Macast/wiki/Custom-Renderer).  
Fell free to submit a pull request to [Macast-plugins](https://github.com/xfangfang/Macast-plugins).  


## FAQ
If you have any questions about this application, please check: [Macast/wiki/FAQ](https://github.com/xfangfang/Macast/wiki/FAQ).  
If this does not solve your problem, please open a new issue to notify us, we are willing to help you solve the problem.

## Screenshots

You can copy the video link after the video is casted：  
<img align="center" width="400" src="https://github.com/xfangfang/xfangfang.github.io/raw/master/assets/img/macast/copy_uri.png" alt="copy_uri" height="auto"/>

Or select a third-party player plug-in  
<img align="center" width="400" src="https://github.com/xfangfang/xfangfang.github.io/raw/master/assets/img/macast/select_renderer.png" alt="select_renderer" height="auto"/>

## Relevant links

[UPnP™ Device Architecture 1.1](http://upnp.org/specs/arch/UPnP-arch-DeviceArchitecture-v1.1.pdf)

[UPnP™ Resources](http://upnp.org/resources/upnpresources.zip)

[UPnP™ ContentDirectory:1 service](http://upnp.org/specs/av/UPnP-av-ContentDirectory-v1-Service.pdf)

[UPnP™ MediaRenderer:1 device](http://upnp.org/specs/av/UPnP-av-MediaRenderer-v1-Device.pdf)

[UPnP™ AVTransport:1 service](http://upnp.org/specs/av/UPnP-av-AVTransport-v1-Service.pdf)

[UPnP™ RenderingControl:1 service](http://upnp.org/specs/av/UPnP-av-RenderingControl-v1-Service.pdf)

[python-upnp-ssdp-example](https://github.com/ZeWaren/python-upnp-ssdp-example)
