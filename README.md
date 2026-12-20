<p align="center">
  <a href="https://peifeng.li"><img width="184" alt="AVDB logo" src="https://github.com/li-peifeng/AVdb-Only/raw/main/public/logo.svg" /></a>
</p>
<p align="center">
  <a href="https://hub.docker.com/r/leolitaly/avdb"><img src="https://img.shields.io/docker/pulls/leolitaly/avdb?color=%2348BB78&logo=docker&label=pulls" alt="Docker pulls" /></a>
</p>

# Avdb-OTA

## Go 正式版

[GitHub Latest](https://github.com/li-peifeng/Avdb-OTA/releases/latest) 提供最新的 Avdb Go 正式版，标签为 `go-YYYYMMDD-HHMM`。每次发布包含 Linux AMD64 和 ARM64 的压缩程序及对应的签名清单。打开「关于程序 → 系统更新」，程序会按架构下载并校验签名和摘要，连同内置网页一起升级。

- **已使用旧版 Go 镜像**　早于 `20261220-2039` 的 Go 版只检查预发布，无法通过应用内更新收到这次正式版。请先备份，直接拉取 `leolitaly/avdb:latest`，沿用原数据卷和数据库连接[重建一次容器](https://github.com/li-peifeng/AVdb-Only/wiki/镜像自更新#用-docker-更新-go-镜像)。此后即可通过「系统更新」获取 GitHub Latest。
- **仍在使用 Python 版**　GitHub 已停止分发 Python 更新包。[最后一次 Python 发布记录](https://github.com/li-peifeng/Avdb-OTA/commit/03931e155a95e83c7eb736fc0d8ef80002b4d18d)仅供查阅。旧版无法通过应用内更新切换到 Go。请先停服，完整备份数据库、数据目录和密钥，再用副本按[迁移向导](https://github.com/li-peifeng/AVdb-Only/wiki/安装与部署#从旧版迁移到-go-版)操作。
- **首次安装**　使用 [Docker Hub 的 `leolitaly/avdb:latest`](https://hub.docker.com/r/leolitaly/avdb)，按[部署指南](https://github.com/li-peifeng/AVdb-Only/wiki/安装与部署)配置。
