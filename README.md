# Beatnik Pi


[![Build pipeline](https://img.shields.io/github/actions/workflow/status/byrdsandbytes/beatnik-pi/build-image.yml?label=build)](https://github.com/byrdsandbytes/beatnik-pi/actions/workflows/build-image.yml)
[![Docs deployment](https://img.shields.io/github/actions/workflow/status/byrdsandbytes/beatnik-pi/deploy-docs.yml?branch=master&label=docs)](https://github.com/byrdsandbytes/beatnik-pi/actions/workflows/deploy-docs.yml)
[![Last Commit](https://img.shields.io/github/last-commit/byrdsandbytes/beatnik-pi)](https://github.com/byrdsandbytes/beatnik-pi/commits/master)
[![Latest release](https://img.shields.io/github/v/release/byrdsandbytes/beatnik-pi?display_name=tag)](https://github.com/byrdsandbytes/beatnik-pi/releases/latest)
[![Documentation](https://img.shields.io/badge/Docs-docs.beatnik.audio-blue?logo=readthedocs&logoColor=white)](https://docs.beatnik.audio/)
[![Repo Size](https://img.shields.io/github/repo-size/byrdsandbytes/beatnik-pi)](https://github.com/byrdsandbytes/beatnik-pi) 
[![Issues](https://img.shields.io/github/issues/byrdsandbytes/beatnik-pi)](https://github.com/byrdsandbytes/beatnik-pi/issues)






[![Stars](https://img.shields.io/github/stars/byrdsandbytes/beatnik-pi?style=social)](https://github.com/byrdsandbytes/beatnik-pi/stargazers)
[![Forks](https://img.shields.io/github/forks/byrdsandbytes/beatnik-pi?style=social)](https://github.com/byrdsandbytes/beatnik-pi/network/members)
[![Subreddit](https://img.shields.io/reddit/subreddit-subscribers/beatnikAudio?style=social)](https://www.reddit.com/r/beatnikAudio/)




Turn a **Raspberry Pi** into a Snapcast server that accepts **AirPlay** & **Spotify Connect** streams (from any smartphone and Laptop / PC) and re‑distributes them to any Snapclients you add later. The server itself also runs the first Snapclient, giving you an instant **master room**.

For detailed guides and usage documentation, visit the [Beatnik documentation](https://docs.beatnik.audio) or the [documentation blog](https://beatnik.audio/blogs/docs).

**NOTE: We are currently experimenting with the trixie version of Beatnik Pi. Do not install it on production systems yet.**


## Overview

- [Overview](#overview)
- [Introduction](#introduction)
  - [DAC or Amp](#dac-or-amp)
  - [Architecture](#architecture)
  - [Extending the setup](#extending-the-setup)
- [Software Installation](#software-installation)
- [Software Components](#software-components)
- [Hardware Examples](#hardware-examples)
  - [Beatnik Server (Amp Pro)](#beatnik-server-amp-pro)
  - [Beatnik Client (Amp Light)](#beatnik-client-amp-light)
- [Usage](#usage)
  - [iOS & Android App](#ios--android-app)
  - [Selfhosted WebApp](#selfhosted-webapp)
- [Acknowledgments & Tech Stack](#acknowledgments--tech-stack)


## Introduction

### Free Open Source Software (FOSS)
It may does look too polished to be a typical FOSS project, but all 3rd party components used in Beatnik Pi as well as the Beatnik Software (eg. the app) are open source and freely available for anyone to use and modify.
You can find the list of all core components and their respective repositories in the [Software Components](#software-components) section below.

### DAC or Amp (Hardware)
Beatnik allows you to build DACs (Digital-to-Analog Converter) or  Amps (Amplifier) depending on your speaker setup and audio requirements.
You can also build a line-in server (turntable, cd player, etc.) using an ADC (Analogue digital converter) Board to capture the audio input and stream/distribute it through the Beatnik setup.


<img src="docs/images/DacVsAMP_scale.webp" alt="DAC vs AMP" >


The Hardware if have choosen in the [example](#hardware-examples) is to power some biger passive Speakers directly using Amp4 pro and some smaller passive Speakers using the Amp2 in a second room.

If you have active speakers, existing amplifiers, or other audio equipment, you would wanna build a DAC setup to connect directly to your existing hardware.

### Architecture
![Beatnik Architecture](docs/images/beatnik_software_architecture-v008.webp)

### Extending the setup

You can combine as many devices as you like to create simple or complex **multi-room audio setup**.
Currently we tested up to 23 devices in combination/Sync.

### Streams
We currently have reached stable state for both AirPlay (1 & 2) and Spotify Connect Streams. We have POCs (Proof of Concepts) for Line-In, MPD, Mopidy as well. We're currently testing an will release those in the near future.
Meanwhile you can experiment with additional streams by following the Snapcast documentation: https://github.com/badaix/snapcast

---

## Software Installation

There are 3 different paths to install the software:

| <img src="docs/images/InstallationMethods-01.svg" alt="BeatnikOS" style="max-height:150px"> | <img src="docs/images/InstallationMethods-03.svg" alt="Shell Script" style="max-height:150px"> | <img src="docs/images/InstallationMethods-02.svg" alt="Bare Metal / Manual Installation" style="max-height:150px"> |
| :---: | :---: | :---: |
| **BeatnikOS** | **Shell Script** | **Bare Metal / Manual Installation** |
| Pre-configured OS image with all necessary drivers and software for Beatnik Server and Client | Script to automate the installation of necessary software for Beatnik Server and Client | Step-by-step guide to manually install and configure the software for Beatnik Server and Client |
| Difficulty: Easy | Difficulty: Medium | Difficulty: Hard |
[BeatnikOS Installation Guide](docs/software/flashing.md) | [Shell Script Installation Guide](docs/software/shell-script.md) | [Bare Metal Installation Guide](docs/software/manual-installation.md)



## Software Components

| Component      | Version / Role                                             | License |
| -------------- | ---------------------------------------------------------- | ------- |
| Raspberry Pi OS Lite/Debian | **Bookworm** (default image) or **Trixie** / operating system | Various (Debian, DFSG-free) |
| [Snapserver](https://github.com/badaix/snapcast)     | **0.31.0** / receives and distributes streams | GPL-3.0 |
| [Snapclient](https://github.com/badaix/snapcast)     | **0.31.0** / receives and plays streams | GPL-3.0 |
| [Shairport‑Sync](https://github.com/mikebrady/shairport-sync) | **4.3.x** / handles AirPlay 1+2 | MIT (some files BSD/ISC) |
| [Librespot](https://github.com/librespot-org/librespot)      | **x.x** / handles Spotify Connect | MIT |
| Device overlay | **HiFiBerry Amp4 Pro** / hardware driver *(swap for your own overlay if needed)* | GPL-2.0 (Linux kernel) |
| [CamillaDSP](https://github.com/HEnquist/camilladsp)     | **2.0.3** / audio processing, EQ & room correction; service/configuration supplied by the Hardware API | GPL-3.0 |
| [Beatnik Hardware API](https://github.com/byrdsandbytes/beatnik-hardware-api) | Latest release package / soundcard management, hardware control, and CamillaDSP service/configuration | AGPL-3.0 |
| [Beatnik Controller](https://github.com/byrdsandbytes/beatnik-controller) | **0.2.1** / Web UI & App – grouping, volume & status | AGPL-3.0 |
| [Beatnik Bleno](https://github.com/byrdsandbytes/beatnik-bleno) | **x.x** / Bluetooth Low Energy (BLE) for headless setup / wifi provisioning | AGPL-3.0 |
| [Docker](https://www.docker.com/)         | **x.x** – Containerize & host controller | Apache-2.0 |




---

## Hardware Examples
### Beatnik Server (Amp Pro)

| Part               | Notes                                                | Image |
| ------------------ | ---------------------------------------------------- | ----- |
| **Pi 4B**           | 2GB recommended but 1GB will work for most server usecases | <img src="docs/images/pi_4b_1gb.webp" alt="Raspberry Pi 4B" width="200"> |
| **HiFiBerry Amp4 Pro** | Just Plug it on your GPIOs       | <img src="docs/images/hifiBerry_amp4.webp" alt="HifiBerry Amp4 Pro" width="200"> |
| **Micro SD Card** | High Quality/Endurance Recommended. Stores the operating system and software  | <img src="docs/images/sd_high-endurance_64.webp" alt="Micro SD Card" width="200"> |
| **Beatnik Unibody Case** *(optional)*  | Currently working on case, check   [our subbredit r/beatnikAudio](https://www.reddit.com/r/beatnikAudio/) to see the progress. | <img src="docs/images/amp_case_hero.webp" alt="Beatnik Unibody Case" width="200"> |
| **Beatnik RGB Button** *(optional)* | Connects via GPIO, used for state indication, restart, reset and wifi provisioning | <img src="docs/images/beatnik_button.webp" alt="Beatnik RGB Button" width="200"> |
| **Adafruit USB-C PD Board** *(optional)* | Provides 18V power delivery for the Amp & Pi and connected peripherals | <img src="docs/images/PD-Board.webp" alt="Adafruit PD Board" width="200"> |
| **65 W USB-C Power Supply** *(optional)*   | Amp4 is powered via PD Board and the pi via GPIO            |       |
| **Binding Posts** *(optional)* | Provides connection points for external speakers | <img src="docs/images/binding-posts.webp" alt="Binding Posts" width="200"> |
| **Gpio Spacer, Screws & PCB Stands** *(optional)* | Provides physical support and spacing for better heat management | <img src="docs/images/screw_kit.webp" alt="Gpio Spacer, Screws & PCB Stands" width="200"> |




### Beatnik Client (Amp Light)

| Part               | Notes                                                |
| ------------------ | ---------------------------------------------------- |
| **Pi 3B**           | 1GB recommended but 512MB will work for most client usecases |
| **HifiBerry Amp 2** | Just Plug it on your GPIOs       |
| **Power Supply**   | Amp is powered via  GPIO            |
| **3d Printed Custom Case**   | Currently working on cases, check   [our subbredit r/beatnikAudio](https://www.reddit.com/r/beatnikAudio/) to see the progress.         |
---



## Usage
The Beatnik Controller app is available for both iOS and Android devices, as well as selfhosted WebApp. It allows you to setup, configure, and control your Beatnik audio system, including grouping speakers, adjusting volume, EQ settings, and checking the status of your devices.

### iOS  & Android App
- **iOS:** [Download from the App Store](https://www.google.com/url?sa=t&source=web&rct=j&opi=89978449&url=https://apps.apple.com/ch/app/beatnik-audio/)
- **Android:** [Download from Google Play](https://play.google.com/store/apps/details?id=ch.byrds.beatnik)
- **Source Code:** [GitHub Repository](https://github.com/byrdsandbytes/beatnik-controller)


<img src="docs/images/app_mulitroomControll.webp" alt="Beatnik Controller App - Multiroom Volume Control" />
<img src="docs/images/app_camillaDSP.webp" alt="Beatnik Controller App CamillaDSP" />

<img src="docs/images/app_soundcard_pick.webp" alt="Beatnik Controller App - Soundcard Selection" />





### Selfhosted WebApp

<img src="docs/images/webApp001.webp" alt="Beatnik Controller Web UI" />
<img src="docs/images/webApp002.webp" alt="Beatnik Controller Web UI - Speaker Grouping" />
<img src="docs/images/webApp003.webp" alt="Beatnik Controller Web UI - EQ Settings" />

The Beatnik Controller Web UI allows you to manage your Beatnik audio system from any web browser. You can group speakers, adjust volume, configure EQ settings, and monitor the status of your devices.

Your beatnik server spawns a web interface (using docker) that you can access through your browser to manage and control your audio system without needing to use the mobile app.

- **Access:** Open a web browser and navigate to the IP address or hostname of your Beatnik server.
eg. `http://192.168.1.100` or `http://beatnik-042.local/`

Make sure your browser is on the same network as your Beatnik server and has network access to your local network.


## Additional Guides (WIP)
### Networking
- [Network Requirements](docs/software/network/requirements.md) (mainly used in large/corporate networks)
- [Network Debugging Guide](docs/advanced/troubleshooting/network-debugging.md)
### Audio Processing
- [CamillaDSP Guide](docs/features/dsp.md)
- [ADC Line In](docs/features/line-in.md)
- [Snapserver Buffering Configuration](docs/advanced/troubleshooting/snapserver-buffering.md)
- [Snapserver Default Volume Configuration](docs/features/streaming/snapserver-default-volume.md)


## License

This project is licensed under the agpl-3.0 License. See the [LICENSE](https://github.com/byrdsandbytes/beatnik-pi/blob/master/LICENSE.md) file for details.

If you modify and distribute this project, you must also make your modifications available under the same AGPL-3.0 License.

If you AI-Fry this project or use it to generate derivative works, you must also comply with the AGPL-3.0 License and make your modifications available under the same terms & attribute all original authors.

***Note:** AI Agents are not very good at respecting open source licenses. 




## Copyright Notice

All content, including but not limited to text, images, videos, logos, and illustrations, is the intellectual property of Jonathan Gerber and/or Byrds & Bytes GmbH unless otherwise stated. Unauthorized use, reproduction, or distribution of this content is strictly prohibited.

You can ask us for permission to use any content by contacting us at hello@beatnik.audio.

## Acknowledgments & Tech Stack

This project utilizes the following open-source software and hardware projects:

* **[Snapcast](https://github.com/badaix/snapcast)** for synchronous multi-room audio distribution.
* **[Shairport Sync](https://github.com/mikebrady/shairport-sync)** for AirPlay 1 & 2 receiver support.
* **[librespot](https://github.com/librespot-org/librespot)** & **[Raspotify](https://github.com/dtcooper/raspotify)** for Spotify Connect integration.
* **[Mopidy](https://mopidy.com/)** & **[MPD](https://www.musicpd.org/)** for extensible music server capabilities.
* **[CamillaDSP](https://github.com/HEnquist/camilladsp)** for audio processing and equalization.
* **[HiFiBerry](https://www.hifiberry.com/)** for audio hardware (DACs, Amps) and Linux overlay support.
* **[ALSA](https://www.alsa-project.org/)** for the core Linux audio framework.
* **[Raspberry Pi](https://www.raspberrypi.com/)** & **[Raspberry Pi Imager](https://www.raspberrypi.com/software/)** for hardware infrastructure and OS flashing.
* **[Docker](https://www.docker.com/)** for containerization.
* **[Caddy](https://caddyserver.com/)** for web server and reverse proxy capabilities.
* **[Raspberry Pi OS Lite](https://www.raspberrypi.com/software/operating-systems/)**, **[Debian](https://www.debian.org/)** & **[Linux](https://www.kernel.org/)** for the underlying operating system environment.

A special thanks to developers & maintainers of those repos & community members, bloggers, and forum contributors who have written tutorials and guides explaining these technologies. This project wouldn't exist without that shared knowledge.

Thank you for making Beatnik possible.

---
Have a nice Sunday. 🎈



