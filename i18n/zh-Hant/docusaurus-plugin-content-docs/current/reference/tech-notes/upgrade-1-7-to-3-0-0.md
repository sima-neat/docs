---
title: "從 1.7.0 升級到 3.0.0"
description: "以三個步驟將 Modalix DevKit 從 Yocto 1.7 升級到 eLxr 3.0.0。"
sidebar_position: 4
---

# 從 1.7.0 升級到 3.0.0

本指南說明如何將執行 Yocto Linux **1.7** 的 Modalix DevKit 升級到 eLxr **3.0.0**。不支援直接升級。DevKit 必須先經過 eLxr 2.0 和 2.1.3：

1. 將 Yocto 1.7 轉換為 eLxr 2.0。
2. 使用 `sima-cli update` 將 eLxr 2.0 更新至 2.1.3。
3. 將 2.1.3 轉換為 3.0.0。

每個步驟都附有完整程序的連結。本頁說明每個步驟要使用的值。

## 開始之前

- **備份** DevKit 上需要的檔案和設定。步驟 1 和步驟 3 會覆寫 eMMC。
- **在主機上安裝最新的 `sima-cli`。** 在 Windows 主機上，請在 **Windows Subsystem for Linux (WSL)** 的 Ubuntu 中安裝並執行 `sima-cli`。不支援原生 Windows NetBoot。請依照 [WSL 網路設定說明](/hardware/getting-started/firmware-update/net-boot#windows-hosts)操作。

  ```bash
  curl -fsSL https://artifacts.neat.sima.ai/sima-cli/linux-mac.sh | bash
  ```

- 在 DevKit 與主機之間**連接序列纜線**。在 1.7 上，主機無法透過 SSH 設定網路啟動，因此步驟 1 使用序列主控台。請參閱[序列連線](/hardware/getting-started/setup-serial)。
- **將 DevKit 的乙太網路連接埠連接到主機。** 請使用 Gigabit 或更快的連線。
- **確認主機可以連上網際網路。** 步驟 2 中 DevKit 也需要連上網際網路。

檢查 DevKit 目前執行的韌體。在 **DevKit 上**執行此命令：

```bash
cat /etc/buildinfo
```

輸出會顯示 `DISTRO = poky` 和 1.7 版本。如果顯示 `DISTRO = eLxr`，請略過步驟 1，從符合該版本的步驟開始。

## 步驟 1. 將 Yocto 1.7 轉換為 eLxr 2.0

請依照[轉換為 eLxr](./elxr-conversion.mdx) 操作。在該指南使用 2.1.3 的地方，一律改用版本 **2.0.0**：

1. 更新 tRoot。在 DevKit 位於 `192.168.1.20` 的情況下，在**主機上**執行此命令：

   ```bash
   sima-cli update --ip 192.168.1.20 2.0.0 --troot_only
   ```

   更新完成後，**將 DevKit 關閉電源再重新開啟**。

2. 依照[網路啟動復原](/hardware/getting-started/firmware-update/net-boot)，以網路啟動 eLxr 2.0.0 映像檔並燒錄到 eMMC：
   - **步驟 2（啟動 TFTP 伺服器）：** 使用 `--boardtype modalix --fwtype elxr -v 2.0.0`。
   - **步驟 3（設定 U-Boot）：** 使用序列主控台。
   - **步驟 4（燒錄）：** 在 `netboot>` 提示字元輸入 `f`，燒錄完成後接受重新開機提示。

3. DevKit 重新開機後，在 **DevKit 上**執行 `cat /etc/buildinfo`。確認顯示 `DISTRO = eLxr` 和版本 **2.0.0**。

## 步驟 2. 使用 sima-cli 更新至 2.1.3

請在 **DevKit 上**執行此步驟的命令。在 eLxr 2.x 上，`sima-cli update` 必須在 DevKit 本身執行，而不是從主機執行。DevKit 需要連上網際網路。請參閱[網路設定](/hardware/getting-started/standalone-mode/network)。

1. 安裝最新的 `sima-cli`：

   ```bash
   curl -fsSL https://artifacts.neat.sima.ai/sima-cli/linux-mac.sh | bash
   ```

2. 更新至 2.1.3：

   ```bash
   sima-cli update -v 2.1.3
   ```

3. 出現提示時重新啟動 DevKit。
4. 執行 `cat /etc/buildinfo`，確認版本為 **2.1.3**。

如需此更新方法的詳細資訊，請參閱[使用 sima-cli 更新](/hardware/getting-started/firmware-update/sima-cli)。

## 步驟 3. 將 2.1.3 轉換為 3.0.0

由於 DevKit 已在執行 2.1.3，請從[從 2.1.3 升級到 3.0.0](./convert-2-1-3-to-3-0-0.md) 的**第 2 節**開始操作。簡而言之，在**主機上**執行此命令，其中 `{ip}` 是 DevKit 的 IP 位址：

```bash
sima-cli bootimg -v 3.0.0 --netboot --devkit {ip} --autoflash
```

在 Ubuntu（包括 WSL 中的 Ubuntu）上，請使用 `sudo` 執行：

```bash
sudo "$(which sima-cli)" bootimg -v 3.0.0 --netboot --devkit {ip} --autoflash
```

DevKit 重新開機後，在 **DevKit 上**執行 `cat /etc/buildinfo`，確認版本為 **3.0.0**。

從 3.0.0 起，請使用 [`sima-cli update`](/hardware/getting-started/firmware-update/sima-cli) 更新至之後的版本，不需要再進行轉換。
