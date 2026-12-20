# Setup

How the Raspberry Pi was set up as a headless camera device (no monitor or keyboard), managed from a Windows PC over SSH.

## Hardware

- Raspberry Pi 4 Model B (4 GB), with a case, fan and heatsinks
- OV5647 camera module with IR LEDs and light sensors (no IR-cut filter), connected to the Pi's CAMERA port with a 15-pin ribbon cable
- 32 GB microSD card
- 5V / 3A USB-C power supply

## 1. Install the operating system

Written to the microSD card with **Raspberry Pi Imager** on Windows:

- **Device:** Raspberry Pi 4
- **OS:** Raspberry Pi OS Lite (64-bit), based on Debian Trixie, with no desktop. This leaves more memory and CPU for vision and ML.
- **Settings applied before first boot:**
  - hostname
  - user account
  - Wi-Fi
  - time zone
  - **SSH enabled**

Because these settings are applied before the first boot, the Pi joins the network and accepts SSH connections without ever being connected to a screen.

## 2. Connect over SSH

From PowerShell on the PC (same network as the Pi):

    ssh <user>@<hostname>.local

On the first connection, SSH asks to confirm the Pi's host key fingerprint. The fingerprint is then saved in `known_hosts`.

Verify the hardware and update the system:

    cat /proc/device-tree/model     # board model
    free -h                         # available memory
    sudo apt update                 # refresh the package lists
    sudo apt full-upgrade -y        # install available updates

## 3. Verify the camera

    rpicam-hello --list-cameras     # should list the ov5647 sensor
    rpicam-still -o ~/couch-guard/captures/test.jpg

Copy an image to the PC to view it. Run this on the PC, not on the Pi:

    scp <user>@<hostname>.local:~/couch-guard/captures/test.jpg .

## 4. Live view for positioning the camera

To aim the camera, the Pi streams live H.264 video over the local network:

    rpicam-vid -t 0 -n --inline --listen -o tcp://0.0.0.0:8888

- `-t 0`: run until stopped (Ctrl+C)
- `-n`: no local preview window
- `--inline`: repeat the stream headers, so a viewer can join mid-stream
- `--listen`: wait for a client to connect
- `-o tcp://0.0.0.0:8888`: serve the video on TCP port 8888

On the PC, open it in VLC: **Media → Open Network Stream** → `tcp/h264://<hostname>.local:8888`

Only one program can use the camera at a time, so the stream must be stopped before capturing stills with `rpicam-still`.

## Shutting down

    sudo shutdown now

Wait for the green activity LED to stop before removing power, to avoid corrupting the SD card.
