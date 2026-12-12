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
- Release：[`20261213-0053`](https://github.com/li-peifeng/Avdb-OTA/releases/tag/20261213-0053)
- Manifest：[`manifest.json`](https://github.com/li-peifeng/Avdb-OTA/releases/download/20261213-0053/manifest.json)
- 版本：`20261213-0053`
- 加密包：[`avdb-20261213-0053.pkg.enc`](https://github.com/li-peifeng/Avdb-OTA/releases/download/20261213-0053/avdb-20261213-0053.pkg.enc)
- 签名算法：Ed25519
- 签名 `key_id`：`2026-next`
- 加密算法：AES-256-GCM
- 应用内 OTA 最低镜像版本：`20261209-2150`
- 更新摘要：
  订阅站点新增 LTXJAV，该站全部资源均按 LTX 破解匹配，支持“只限 LTX”和“LTX 破解优先”。
  多链接资源卡片可选单条或全部下载，开启快捷下载后选好链接即可直接推送。
  LTXJAV 按 TG 频道发布时间从新到旧排列，保留消息中的发行日期，加快打开版块和翻页的速度。
  修复 CD2 重复下载时误报成功的问题，已存在的任务会提示“下载失败：任务重复”。
  修复 LTXJAV 读取 TG 原帖照片时排队超时的问题，合并查询积压的原帖，网络异常后继续重试补图。
  修复 PostgreSQL 大型资源库筛选“未入库”或“未下载”时长时间卡住的问题，同时加快“已入库”筛选和翻页。
  加快 TG 监控的历史补查、机器人取链、转发和补封面，积压时可同时处理其他就绪任务。
  修复 TG 补封面在请求排队时反复超时的问题，单条失败后继续处理其它资源，并显示待处理数量和下次重试时间。
  修复 LTXJAV 部分资源缺少封面的问题，支持 259LUXU1508 这类番号，同号资源和 JavDB 都没有可用封面时取 TG 原帖第一张照片。
  加快资源列表翻页，以及按已入库、已下载状态筛选资源。
  加快订阅和影片详情查找本地磁链，缩短 LTX 归档查找 ED2K 原始文件名的等待时间。
  手机浏览资源列表时滚动更顺畅，打开同号资源弹窗时减少重复请求。
  加快数据库设置页的番号统计和首页演员计数，减少演员列表翻页时的等待。
  TG 监控新增 LTXJAV，自动补齐标题和封面，支持独立导入、导出和清除。
  修复 Emby 删除文件夹后，影片删除通知漏显示媒体类型的问题。
  修复 Emby 洗版时只通知删除文件夹目录 ID 时，Avdb 漏处理文件夹内影片的问题。
  修复 PostgreSQL 启动时创建 Emby 番号索引失败的问题。
  应用内升级默认最多等待新版本启动 120 秒，避免启动较慢时过早回滚。
  JavDB 账号密码登录新增图形验证码，适配新版登录流程。
  修复 PostgreSQL 下资源较多时筛选已下载、未下载或指定 Emby 媒体库报错的问题。
- 公钥 keyring：[`ota-signing-keyring.json`](./ota-signing-keyring.json)
<!-- AVDB-OTA-CURRENT-RELEASE:END -->

当前发布版本使用 Manifest 指定的签名密钥，双 keyring 客户端可以从旧签名版本
跨到新签名版本。

## 注意： 修改任意文件内容会使签名失效，将不能安装使用。
