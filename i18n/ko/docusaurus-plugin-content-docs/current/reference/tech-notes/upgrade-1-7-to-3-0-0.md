---
title: "1.7.0에서 3.0.0으로 업그레이드"
description: "Modalix DevKit을 Yocto 1.7에서 eLxr 3.0.0으로 세 단계에 걸쳐 업그레이드합니다."
sidebar_position: 4
---

# 1.7.0에서 3.0.0으로 업그레이드

이 가이드에서는 Yocto Linux **1.7**을 실행하는 Modalix DevKit을 eLxr **3.0.0**으로 업그레이드합니다. 직접 업그레이드는 지원되지 않습니다. DevKit은 먼저 eLxr 2.0과 2.1.3을 거쳐야 합니다.

1. Yocto 1.7을 eLxr 2.0으로 변환합니다.
2. `sima-cli update`로 eLxr 2.0을 2.1.3으로 업데이트합니다.
3. 2.1.3을 3.0.0으로 변환합니다.

각 단계에는 전체 절차로 연결되는 링크가 있습니다. 이 페이지에서는 각 단계에서 사용할 값을 안내합니다.

## 시작하기 전에

- DevKit에서 필요한 파일과 설정을 **백업**하십시오. 1단계와 3단계에서 eMMC를 덮어씁니다.
- **호스트에 최신 `sima-cli`를 설치**하십시오. Windows 호스트에서는 **Windows Subsystem for Linux (WSL)**의 Ubuntu에 `sima-cli`를 설치하여 실행하십시오. 네이티브 Windows NetBoot는 지원되지 않습니다. [WSL 네트워킹 안내](/hardware/getting-started/firmware-update/net-boot#windows-hosts)를 따르십시오.

  ```bash
  curl -fsSL https://artifacts.neat.sima.ai/sima-cli/linux-mac.sh | bash
  ```

- DevKit과 호스트 사이에 **시리얼 케이블을 연결**하십시오. 1.7에서는 호스트가 SSH로 넷부트를 설정할 수 없으므로 1단계에서 시리얼 콘솔을 사용합니다. [시리얼 연결](/hardware/getting-started/setup-serial)을 참조하십시오.
- **DevKit의 이더넷 포트를 호스트에 연결**하십시오. 기가비트 이상의 링크를 사용하십시오.
- **호스트가 인터넷에 연결되어 있는지 확인**하십시오. 2단계에서는 DevKit도 인터넷에 연결되어 있어야 합니다.

DevKit이 현재 실행 중인 펌웨어를 확인합니다. **DevKit에서** 다음 명령을 실행합니다.

```bash
cat /etc/buildinfo
```

출력에 `DISTRO = poky`와 1.7 버전이 표시됩니다. `DISTRO = eLxr`가 표시되면 1단계를 건너뛰고 해당 버전에 맞는 단계부터 시작하십시오.

## 1단계. Yocto 1.7을 eLxr 2.0으로 변환

[eLxr로 변환](./elxr-conversion.mdx)을 따르십시오. 해당 가이드에서 2.1.3을 사용하는 모든 곳에 버전 **2.0.0**을 사용합니다.

1. tRoot를 업데이트합니다. DevKit이 `192.168.1.20`에 있는 상태에서 **호스트에서** 다음 명령을 실행합니다.

   ```bash
   sima-cli update --ip 192.168.1.20 2.0.0 --troot_only
   ```

   업데이트가 완료되면 **DevKit의 전원을 껐다가 다시 켜십시오**.

2. [넷부트 복구](/hardware/getting-started/firmware-update/net-boot)에 따라 eLxr 2.0.0 이미지를 넷부트하고 eMMC에 플래시합니다.
   - **2단계(TFTP 서버 시작):** `--boardtype modalix --fwtype elxr -v 2.0.0`을 사용합니다.
   - **3단계(U-Boot 설정):** 시리얼 콘솔을 사용합니다.
   - **4단계(플래시):** `netboot>` 프롬프트에서 `f`를 입력하고, 플래시가 완료되면 재부팅 프롬프트를 수락합니다.

3. DevKit이 재부팅되면 **DevKit에서** `cat /etc/buildinfo`를 실행합니다. `DISTRO = eLxr`와 버전 **2.0.0**이 표시되는지 확인하십시오.

## 2단계. sima-cli로 2.1.3으로 업데이트

이 단계의 명령은 **DevKit에서** 실행하십시오. eLxr 2.x에서는 `sima-cli update`를 호스트가 아닌 DevKit 자체에서 실행해야 합니다. DevKit은 인터넷에 연결되어 있어야 합니다. [네트워크 설정](/hardware/getting-started/standalone-mode/network)을 참조하십시오.

1. 최신 `sima-cli`를 설치합니다.

   ```bash
   curl -fsSL https://artifacts.neat.sima.ai/sima-cli/linux-mac.sh | bash
   ```

2. 2.1.3으로 업데이트합니다.

   ```bash
   sima-cli update -v 2.1.3
   ```

3. 안내가 표시되면 DevKit을 재부팅합니다.
4. `cat /etc/buildinfo`를 실행하여 버전이 **2.1.3**인지 확인합니다.

이 업데이트 방법에 대한 자세한 내용은 [sima-cli로 업데이트](/hardware/getting-started/firmware-update/sima-cli)를 참조하십시오.

## 3단계. 2.1.3을 3.0.0으로 변환

DevKit이 이미 2.1.3을 실행하고 있으므로 [2.1.3에서 3.0.0으로 변환](./convert-2-1-3-to-3-0-0.md)의 **섹션 2**부터 따르십시오. 요약하면 **호스트에서** 다음 명령을 실행합니다. `{ip}`는 DevKit의 IP 주소입니다.

```bash
sima-cli bootimg -v 3.0.0 --netboot --devkit {ip} --autoflash
```

Ubuntu(WSL의 Ubuntu 포함)에서는 `sudo`와 함께 실행합니다.

```bash
sudo "$(which sima-cli)" bootimg -v 3.0.0 --netboot --devkit {ip} --autoflash
```

DevKit이 재부팅되면 **DevKit에서** `cat /etc/buildinfo`를 실행하여 버전이 **3.0.0**인지 확인합니다.

3.0.0부터는 [`sima-cli update`](/hardware/getting-started/firmware-update/sima-cli)로 이후 릴리스로 업데이트할 수 있습니다. 추가 변환은 필요하지 않습니다.
