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
- Release：[`20261128-2246`](https://github.com/li-peifeng/Avdb-OTA/releases/tag/20261128-2246)
- Manifest：[`manifest.json`](https://github.com/li-peifeng/Avdb-OTA/releases/download/20261128-2246/manifest.json)
- 版本：`20261128-2246`
- 加密包：[`avdb-20261128-2246.pkg.enc`](https://github.com/li-peifeng/Avdb-OTA/releases/download/20261128-2246/avdb-20261128-2246.pkg.enc)
- 签名算法：Ed25519
- 签名 `key_id`：`2026-next`
- 加密算法：AES-256-GCM
- 应用内 OTA 最低镜像版本：`20261118-0000`
- 更新摘要：
  统一首页统计卡片在不同列数下的排列，四列显示全部卡片，其他布局显示六张，保留各卡片的跳转入口。
  首页单列和两列布局也显示色花堂与 X1080X 卡片，点击可进入对应站点的资源列表。
  限制 JavDB 评论资源的后台队列，减少扫描大量评论时的内存占用。
  降低排行榜、TOP 250 和新种自动订阅检查历史记录时的内存占用。
  降低演员、系列等聚合订阅检查历史记录和 Emby 入库状态时的内存占用。
  降低搜索大量资源链接和订阅查找本地资源时的内存占用。
  降低在线资源查询入库状态和统计磁力、ED2K 链接数量时的内存占用。
  降低按 Emby 入库状态筛选资源及浏览同系列资源时的内存占用。
  降低浏览资源列表和打开详情时，匹配 Emby 入库状态的内存占用。
  降低 Telegram 机器人补查回复和处理大量待重试取链任务时的内存占用。
  降低 Emby 批量补齐演员信息时的内存占用，取消后停止排队。
  限制 Telegram AI 封面缓存数量，减少长期运行时的内存增长。
  降低启动时补关联旧 Telegram 下载记录的内存占用。
  降低启动时修复缺失 LTX 和 FT.A.V 番号的内存占用。
  降低启动时根据 Telegram 历史补齐 LTX 资源标签的内存占用。
  降低撤回 Telegram 导出资源时核对历史回执的内存占用。
  降低在线更新和导入大型演员映射表时的内存占用。
  降低启动和更新时自动补齐演员页面 ID 的内存占用。
  降低 Emby 刷新大型媒体库时清理旧索引的内存占用。
  限制 JavDB 批量订阅检查的排队数量，减少大量订阅时的内存占用。
- 公钥 keyring：[`ota-signing-keyring.json`](./ota-signing-keyring.json)
<!-- AVDB-OTA-CURRENT-RELEASE:END -->

当前发布版本使用 Manifest 指定的签名密钥，双 keyring 客户端可以从旧签名版本
跨到新签名版本。

## 注意： 修改任意文件内容会使签名失效，将不能安装使用。
