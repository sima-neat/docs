---
title: Upgrade from 1.7.0 to 3.0.0
description: Upgrade a Modalix DevKit from Yocto 1.7 to eLxr 3.0.0 in three steps.
sidebar_position: 4
---

# Upgrade from 1.7.0 to 3.0.0

Use this guide to upgrade a Modalix DevKit that runs Yocto Linux **1.7** to eLxr **3.0.0**. A direct upgrade is not supported. The DevKit must pass through eLxr 2.0 and 2.1.3 first:

1. Convert Yocto 1.7 to eLxr 2.0.
2. Update eLxr 2.0 to 2.1.3 with `sima-cli update`.
3. Convert 2.1.3 to 3.0.0.

Each step links to the full procedure. This page gives the values to use at each step.

## Before You Start

- **Back up** the files and configuration that you need from the DevKit. Steps 1 and 3 overwrite the eMMC.
- **Install the latest `sima-cli` on the host.** On a Windows host, install and run `sima-cli` in Ubuntu under **Windows Subsystem for Linux (WSL)**. Native Windows NetBoot is unsupported. Follow the [WSL networking instructions](/hardware/getting-started/firmware-update/net-boot#windows-hosts).

  ```bash
  curl -fsSL https://artifacts.neat.sima.ai/sima-cli/linux-mac.sh | bash
  ```

- **Connect a serial cable** between the DevKit and the host. On 1.7, the host cannot configure netboot over SSH, so Step 1 uses the serial console. See [Serial Connection](/hardware/getting-started/setup-serial).
- **Connect the DevKit's Ethernet port to the host.** Use a Gigabit link or faster.
- **Make sure the host has Internet access.** The DevKit also needs Internet access in Step 2.

Check the firmware the DevKit runs now. Run this command **on the DevKit**:

```bash
cat /etc/buildinfo
```

The output shows `DISTRO = poky` and a 1.7 version. If it shows `DISTRO = eLxr`, skip Step 1 and start from the step that matches the version.

## Step 1. Convert Yocto 1.7 to eLxr 2.0

Follow [Convert to eLxr](./elxr-conversion.mdx). Use version **2.0.0** wherever that guide uses 2.1.3:

1. Update tRoot. Run this command **on the host**, with the DevKit at `192.168.1.20`:

   ```bash
   sima-cli update --ip 192.168.1.20 2.0.0 --troot_only
   ```

   **Power cycle the DevKit** when the update completes.

2. Netboot the eLxr 2.0.0 image and flash the eMMC by following [Net Boot Recovery](/hardware/getting-started/firmware-update/net-boot):
   - **Step 2 (Start TFTP server):** use `--boardtype modalix --fwtype elxr -v 2.0.0`.
   - **Step 3 (Configure U-Boot):** use the serial console.
   - **Step 4 (Flash):** type `f` at the `netboot>` prompt and accept the reboot prompt when flashing completes.

3. After the DevKit reboots, run `cat /etc/buildinfo` **on the DevKit**. Check that it shows `DISTRO = eLxr` and version **2.0.0**.

## Step 2. Update to 2.1.3 with sima-cli

Run the commands in this step **on the DevKit**. On eLxr 2.x, `sima-cli update` must run on the DevKit itself, not from the host. The DevKit needs Internet access. See [Network Setup](/hardware/getting-started/standalone-mode/network).

1. Install the latest `sima-cli`:

   ```bash
   curl -fsSL https://artifacts.neat.sima.ai/sima-cli/linux-mac.sh | bash
   ```

2. Update to 2.1.3:

   ```bash
   sima-cli update -v 2.1.3
   ```

3. Reboot the DevKit when instructed.
4. Run `cat /etc/buildinfo` and check that the version is **2.1.3**.

For more about this update method, see [Update with sima-cli](/hardware/getting-started/firmware-update/sima-cli).

## Step 3. Convert 2.1.3 to 3.0.0

Follow [Convert from 2.1.3 to 3.0.0](./convert-2-1-3-to-3-0-0.md), starting at **Section 2**, because the DevKit already runs 2.1.3. In short, run this command **on the host**, where `{ip}` is the DevKit's IP address:

```bash
sima-cli bootimg -v 3.0.0 --netboot --devkit {ip} --autoflash
```

On Ubuntu, including Ubuntu under WSL, run it with `sudo`:

```bash
sudo "$(which sima-cli)" bootimg -v 3.0.0 --netboot --devkit {ip} --autoflash
```

After the DevKit reboots, run `cat /etc/buildinfo` **on the DevKit** and check that the version is **3.0.0**.

From 3.0.0, update to later releases with [`sima-cli update`](/hardware/getting-started/firmware-update/sima-cli). No more conversions are needed.
