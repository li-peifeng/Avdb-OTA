<p align="center">
  <a href="https://peifeng.li"><img width="184" alt="AVDB logo" src="https://github.com/li-peifeng/AVdb-Only/raw/main/public/logo.svg" /></a>
</p>
<p align="center">
  <a href="https://hub.docker.com/r/leolitaly/avdb"><img src="https://img.shields.io/docker/pulls/leolitaly/avdb?color=%2348BB78&logo=docker&label=pulls" alt="Docker pulls" /></a>
</p>

# Avdb-OTA

## Go 正式版

[Docker Hub 的 `leolitaly/avdb:latest`](https://hub.docker.com/r/leolitaly/avdb) 提供 Linux AMD64 和 ARM64 镜像。Python 版用户请先停止旧服务、完整备份并用副本完成[首次迁移](https://github.com/li-peifeng/AVdb-Only/wiki/安装与部署#从旧版迁移到-go-版)。旧版应用内更新无法直接安装 Go 程序。

Go 版在「关于 → 系统更新」检查 [`go-YYYYMMDD-HHMM` 发布](https://github.com/li-peifeng/Avdb-OTA/releases)。启动器按架构校验签名和摘要，程序与内置网页一起升级。为兼容旧版客户端，Go 包在这里显示为 **Pre-release**，GitHub 的 **Latest** 保留给 Python 版。[更新说明](https://github.com/li-peifeng/AVdb-Only/wiki/镜像自更新)

## Python 版最后发布

以下 Manifest 和加密包仅供旧镜像使用。

<!-- AVDB-OTA-CURRENT-RELEASE:START -->
- Release：[`20261217-1208`](https://github.com/li-peifeng/Avdb-OTA/releases/tag/20261217-1208)
- Manifest：[`manifest.json`](https://github.com/li-peifeng/Avdb-OTA/releases/download/20261217-1208/manifest.json)
- 版本：`20261217-1208`
- 加密包：[`avdb-20261217-1208.pkg.enc`](https://github.com/li-peifeng/Avdb-OTA/releases/download/20261217-1208/avdb-20261217-1208.pkg.enc)
- 签名算法：Ed25519
- 签名 `key_id`：`2026-next`
- 加密算法：AES-256-GCM
- 应用内 OTA 最低镜像版本：`20261217-0921`
- 更新摘要：
  所有资源统一按添加时间从新到旧排列，最近添加的旧片也能排在前面。
  修复部分用户升级 qBittorrent 后无法推送下载的问题，兼容账号密码和 API Key 登录。
  首次启动自动注册 JavDB 设备，修复新装或升级后无法获取登录验证码的问题。
  适配新版 JavDB App 接口，恢复登录、搜索和资源查询。此前使用网页登录的用户请重新登录一次。
  修复 JavDB App 签名失败时误判账号失效的问题，切换登录失败时保留原账号。
  修复 LTXJAV 筛选「未下载」或「已下载」时卡住的问题，加载失败后可直接重试。
  修复 X1080X「国内成人」等分类在首页误报页面异常的问题，未登录或缺少会员权限时会提示具体原因。
  多链接资源卡片可选单条或全部下载，开启快捷下载后选好链接即可直接推送。
  移除 FT.A.V 并自动清理旧数据。
  LTXJAV：
  支持在线更新、订阅和自动下载。
  修复监控在番号后带帧率、片名或同一番号有两种写法时漏识别的问题。
  订阅站点支持，该站全部资源均按 LTX 破解匹配，支持“只限 LTX”和“LTX 破解优先”。
  修复读取 TG 原帖照片时排队超时的问题，合并查询积压的原帖，网络异常后继续重试补图。
  按 TG 频道发布时间从新到旧排列，保留消息中的发行日期，加快打开版块和翻页的速度。
  修复部分资源缺少封面的问题，支持 259LUXU1508 这类番号，同号资源和 JavDB 都没有可用封面时取 TG 原帖第一张照片。
  修复 CD2 重复下载时误报成功的问题，已存在的任务会提示“下载失败：任务重复”。
  修复 PostgreSQL 大型资源库筛选“未入库”或“未下载”时长时间卡住的问题，同时加快“已入库”筛选和翻页。
  加快 TG 监控的历史补查、机器人取链、转发和补封面，积压时可同时处理其他就绪任务。
  修复 TG 补封面在请求排队时反复超时的问题，单条失败后继续处理其它资源，并显示待处理数量和下次重试时间。
- 公钥 keyring：[`ota-signing-keyring.json`](./ota-signing-keyring.json)
<!-- AVDB-OTA-CURRENT-RELEASE:END -->

当前发布版本使用 Manifest 指定的签名密钥，双 keyring 客户端可以从旧签名版本
跨到新签名版本。

## 注意： 修改任意文件内容会使签名失效，将不能安装使用。
