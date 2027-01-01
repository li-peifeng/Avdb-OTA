<p align="center">
  <a href="https://peifeng.li"><img width="184" alt="AVDB logo" src="https://github.com/li-peifeng/AVdb-Only/raw/main/public/logo.svg" /></a>
</p>
<p align="center">
  <a href="https://hub.docker.com/r/leolitaly/avdb"><img src="https://img.shields.io/docker/pulls/leolitaly/avdb?color=%2348BB78&logo=docker&label=pulls" alt="Docker pulls" /></a>
</p>

# Avdb-OTA

## Go 正式版

[GitHub Latest](https://github.com/li-peifeng/Avdb-OTA/releases/latest) 提供最新的 Avdb Go 正式版，标签为 `go-YYYYMMDD-HHMM`。每次发布包含 Linux AMD64 和 ARM64 的压缩程序及对应的签名清单。打开「关于程序 → 系统更新」，程序会按架构下载并校验签名和摘要，连同内置网页一起升级。

- **先看镜像版本，再看程序版本。** [Avdb Go `20270101-1846`](https://github.com/li-peifeng/Avdb-OTA/releases/tag/go-20270101-1846) 要求 Docker 镜像至少为 `20270101-0000`。如果镜像更旧、无法识别，或检查更新时提示「Go 升级清单含未知或重复字段」，请备份数据库和整个数据目录，沿用原挂载和数据库连接[拉取镜像并重建容器](https://github.com/li-peifeng/AVdb-Only/wiki/镜像自更新#用-docker-更新-go-镜像)。重建后回到「系统更新」检查。以后升级前请核对目标版本发布说明中的最低镜像要求。
- **升级后核对**　`20270101-0000` 是本次最低镜像版本。确认运行中的程序已达到 `20270101-1846` 后，可在「访问令牌 → 目前开放接口」查看[资源查询与取链](https://github.com/li-peifeng/AVdb-Only/wiki/API接口#按原帖取链)及[手动下载](https://github.com/li-peifeng/AVdb-Only/wiki/API接口#手动下载与批量进度)。取链可能消耗额度，测试令牌请使用[只读查询](https://github.com/li-peifeng/AVdb-Only/wiki/API接口#按番号查询资源)。[完整更新日志](https://github.com/li-peifeng/AVdb-Only/wiki/更新日志)
- **仍在使用 Python 版**　GitHub 已停止分发 Python 更新包。[最后一次 Python 发布记录](https://github.com/li-peifeng/Avdb-OTA/commit/03931e155a95e83c7eb736fc0d8ef80002b4d18d)仅供查阅。旧版无法通过应用内更新切换到 Go。请先停服，完整备份数据库、数据目录和密钥，再用副本按[迁移向导](https://github.com/li-peifeng/AVdb-Only/wiki/安装与部署#从旧版迁移到-go-版)操作。
- **首次安装**　使用 [Docker Hub 的 `leolitaly/avdb:latest`](https://hub.docker.com/r/leolitaly/avdb)，按[部署指南](https://github.com/li-peifeng/AVdb-Only/wiki/安装与部署)配置。
