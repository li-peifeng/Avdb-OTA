<p align="center">
  <a href="https://peifeng.li"><img width="184" alt="AVDB logo" src="https://github.com/li-peifeng/AVdb-Only/raw/main/public/logo.svg" /></a>
</p>
<p align="center">
  <a href="https://hub.docker.com/r/leolitaly/avdb"><img src="https://img.shields.io/docker/pulls/leolitaly/avdb?color=%2348BB78&logo=docker&label=pulls" alt="Docker pulls" /></a>
</p>

# Avdb-OTA

Avdb 应用层 OTA 发布仓库。Docker 镜像中的稳定 Launcher 从这里读取公开
Manifest，下载加密的应用 Release，并在容器内完成校验、解密、原子切换和健康检查。

## 当前发布

<!-- AVDB-OTA-CURRENT-RELEASE:START -->
- Release：[`20261209-2150`](https://github.com/li-peifeng/Avdb-OTA/releases/tag/20261209-2150)
- Manifest：[`manifest.json`](https://github.com/li-peifeng/Avdb-OTA/releases/download/20261209-2150/manifest.json)
- 版本：`20261209-2150`
- 加密包：[`avdb-20261209-2150.pkg.enc`](https://github.com/li-peifeng/Avdb-OTA/releases/download/20261209-2150/avdb-20261209-2150.pkg.enc)
- 签名算法：Ed25519
- 签名 `key_id`：`2026-next`
- 加密算法：AES-256-GCM
- 应用内 OTA 最低镜像版本：`20261209-2150`
- 需要更新镜像的文件：`launcher/avdb_launcher.py`
- 更新摘要：
  应用内升级默认最多等待新版本启动 120 秒，避免启动较慢时过早回滚。
  JavDB 账号密码登录新增图形验证码，适配新版登录流程。
  修复 PostgreSQL 下资源较多时筛选已下载、未下载或指定 Emby 媒体库报错的问题。
  TG 资源入库时优先复用可用的缓存封面，已有封面的资源不再等待补图。
  资源库按精确番号判定是否入库并显示媒体库名，按资源哈希判定是否已下载。
  入库和下载筛选各保留两种状态，已入库和未入库均可选媒体库。移除同号分类和按文件大小匹配设置。
  修复 Telegram 资源自动入库长时间排队的问题：资源先入库，封面在后台补齐，监控页可查看待入库和待补封面的数量。
  X1080X 新增「LTX」爬取选项，资源与已有的「LTX破解」分开归类。
  适配 JavDB 新图床，修复封面、缩略图、剧照和演员头像无法显示的问题，兼容旧图片地址。
  LTX 资源包只附带 Telegram 原图地址，由接收端按需下载，减少更新包体积。
  旧资源包中的多个链接也会合并，前提是频道原图能确认它们来自同一条 Telegram 消息。
  同一条 Telegram 消息的多个资源链接会合并到一张卡片，显示链接数量，可一次下载或复制全部链接，并保留分卷编号。
  修复 Emby 重名演员合并时部分影片漏处理的问题，遇到临时保存失败会核对后自动重试。
  限制 JavDB 评论资源的后台队列，减少扫描大量评论时的内存占用。
  降低排行榜、TOP 250 和新种自动订阅检查历史记录时的内存占用。
  降低演员、系列等聚合订阅检查历史记录和 Emby 入库状态时的内存占用。
  降低搜索大量资源链接和订阅查找本地资源时的内存占用。
  降低在线资源查询入库状态和统计磁力、ED2K 链接数量时的内存占用。
  降低按 Emby 入库状态筛选资源及浏览同系列资源时的内存占用。
  降低浏览资源列表和打开详情时，匹配 Emby 入库状态的内存占用。
- 公钥 keyring：[`ota-signing-keyring.json`](./ota-signing-keyring.json)
<!-- AVDB-OTA-CURRENT-RELEASE:END -->

当前发布版本使用 Manifest 指定的签名密钥，双 keyring 客户端可以从旧签名版本
跨到新签名版本。

## 注意： 修改任意文件内容会使签名失效，将不能安装使用。
