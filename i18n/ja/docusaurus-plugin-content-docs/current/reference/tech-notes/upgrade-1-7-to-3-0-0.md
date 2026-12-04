---
title: "1.7.0 から 3.0.0 へのアップグレード"
description: "Modalix DevKit を Yocto 1.7 から eLxr 3.0.0 へ 3 つのステップでアップグレードします。"
sidebar_position: 4
---

# 1.7.0 から 3.0.0 へのアップグレード

このガイドでは、Yocto Linux **1.7** を実行している Modalix DevKit を eLxr **3.0.0** にアップグレードします。直接のアップグレードはサポートされていません。DevKit は、まず eLxr 2.0 と 2.1.3 を経由する必要があります。

1. Yocto 1.7 を eLxr 2.0 に変換します。
2. `sima-cli update` で eLxr 2.0 を 2.1.3 に更新します。
3. 2.1.3 を 3.0.0 に変換します。

各ステップには、詳しい手順へのリンクがあります。このページでは、各ステップで使用する値を示します。

## 始める前に

- DevKit から必要なファイルと設定を**バックアップ**してください。ステップ 1 と 3 では eMMC が上書きされます。
- **ホストに最新の `sima-cli` をインストール**してください。Windows ホストでは、**Windows Subsystem for Linux (WSL)** 上の Ubuntu に `sima-cli` をインストールして実行します。ネイティブ Windows での NetBoot には対応していません。[WSL のネットワーク設定](/hardware/getting-started/firmware-update/net-boot#windows-hosts)に従ってください。

  ```bash
  curl -fsSL https://artifacts.neat.sima.ai/sima-cli/linux-mac.sh | bash
  ```

- DevKit とホストの間に**シリアルケーブルを接続**してください。1.7 では、ホストから SSH でネットブートを設定できないため、ステップ 1 ではシリアルコンソールを使用します。[シリアル接続](/hardware/getting-started/setup-serial)を参照してください。
- **DevKit のイーサネットポートをホストに接続**してください。ギガビット以上のリンクを使用してください。
- **ホストがインターネットにアクセスできることを確認**してください。ステップ 2 では DevKit もインターネットにアクセスする必要があります。

DevKit で現在実行しているファームウェアを確認します。次のコマンドを **DevKit 上で**実行します。

```bash
cat /etc/buildinfo
```

出力には `DISTRO = poky` と 1.7 のバージョンが表示されます。`DISTRO = eLxr` と表示される場合は、ステップ 1 を省略し、バージョンに合ったステップから始めてください。

## ステップ 1. Yocto 1.7 を eLxr 2.0 に変換する

[eLxr への変換](./elxr-conversion.mdx)に従ってください。そのガイドで 2.1.3 が使われている箇所では、すべてバージョン **2.0.0** を使用します。

1. tRoot を更新します。DevKit が `192.168.1.20` にある状態で、次のコマンドを **ホスト上で**実行します。

   ```bash
   sima-cli update --ip 192.168.1.20 2.0.0 --troot_only
   ```

   更新が完了したら、**DevKit の電源を入れ直してください**。

2. [ネットブートリカバリ](/hardware/getting-started/firmware-update/net-boot)に従って、eLxr 2.0.0 イメージをネットブートし、eMMC にフラッシュします。
   - **ステップ 2（TFTP サーバーの起動）:** `--boardtype modalix --fwtype elxr -v 2.0.0` を使用します。
   - **ステップ 3（U-Boot の設定）:** シリアルコンソールを使用します。
   - **ステップ 4（フラッシュ）:** `netboot>` プロンプトで `f` を入力し、フラッシュが完了したら再起動のプロンプトを承認します。

3. DevKit が再起動したら、**DevKit 上で** `cat /etc/buildinfo` を実行します。`DISTRO = eLxr` とバージョン **2.0.0** が表示されることを確認してください。

## ステップ 2. sima-cli で 2.1.3 に更新する

このステップのコマンドは **DevKit 上で**実行してください。eLxr 2.x では、`sima-cli update` はホストからではなく DevKit 自体で実行する必要があります。DevKit はインターネットにアクセスできる必要があります。[ネットワーク設定](/hardware/getting-started/standalone-mode/network)を参照してください。

1. 最新の `sima-cli` をインストールします。

   ```bash
   curl -fsSL https://artifacts.neat.sima.ai/sima-cli/linux-mac.sh | bash
   ```

2. 2.1.3 に更新します。

   ```bash
   sima-cli update -v 2.1.3
   ```

3. 指示されたら DevKit を再起動します。
4. `cat /etc/buildinfo` を実行し、バージョンが **2.1.3** であることを確認します。

この更新方法の詳細については、[sima-cli による更新](/hardware/getting-started/firmware-update/sima-cli)を参照してください。

## ステップ 3. 2.1.3 を 3.0.0 に変換する

DevKit はすでに 2.1.3 を実行しているため、[2.1.3 から 3.0.0 への変換](./convert-2-1-3-to-3-0-0.md)の**セクション 2** から始めてください。要約すると、次のコマンドを **ホスト上で**実行します。`{ip}` は DevKit の IP アドレスです。

```bash
sima-cli bootimg -v 3.0.0 --netboot --devkit {ip} --autoflash
```

Ubuntu（WSL 上の Ubuntu を含む）では、`sudo` を付けて実行します。

```bash
sudo "$(which sima-cli)" bootimg -v 3.0.0 --netboot --devkit {ip} --autoflash
```

DevKit が再起動したら、**DevKit 上で** `cat /etc/buildinfo` を実行し、バージョンが **3.0.0** であることを確認します。

3.0.0 以降は、[`sima-cli update`](/hardware/getting-started/firmware-update/sima-cli) で新しいリリースに更新できます。追加の変換は必要ありません。
