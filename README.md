# TWIGalaxyZH · TWiGalaxy 设置面板简体中文

把 **TWiGalaxy**（`com.den.twigalaxy`，注入 X / Twitter 的越狱插件）那个全英文的设置面板变成中文。

```
Downloads      → 下载          Chats        → 聊天
Tweets         → 推文          Profile      → 个人资料
Videos         → 视频          Privacy      → 隐私
Stories        → 故事          Appearance   → 外观
XPremium       → X Premium     Miscellaneous→ 其他
Language       → 语言          Translation  → 翻译
```

## 它怎么工作

- 一个注入 `com.atebits.Tweetie2`（X 客户端）的 dylib：`TWIGalaxyZH.dylib`
- 交换 `UILabel / UIButton / UINavigationItem / UIBarButtonItem / UITextField / UIAlertController / UIAlertAction` 的文本设置方法
- 命中词表就把英文换成中文；词表 275 条，覆盖 TWiGalaxy 1.14 面板里的全部菜单、开关标题、说明文字、弹窗与提示
- 已经是中文的串直接跳过，不会二次翻译

## 安装

deb 结构是 rootless（`/var/jb`），与 TWiGalaxy 1.14 官方 deb 一致。

**A. Sileo / Zebra 本地安装（推荐）**

1. 下载 `com.twigalaxy.zh_1.1.0_iphoneos-arm64.deb`
2. 用「文件」App 存到本机 → Sileo → 软件包 → 右上角 `…` → 本地安装 → 选这个 deb
3. 注销（Respring）

**B. Filza 手动放**

```
把 TWIGalaxyZH.dylib 和 TWIGalaxyZH.plist 放到
/var/jb/Library/MobileSubstrate/DynamicLibraries/
权限 0644 / 0755，然后 respring
```

**C. 无越狱、用注入式 IPA**

把 `TWIGalaxyZH.dylib` 用 TrollFools / Esign / Sideloadly 注入到你的 X IPA 里，重签名安装。

装好后直接开 X → TWiGalaxy 面板即为中文。想还原：删掉这两个文件并 respring。

## 30 秒先看效果（Frida，无需编译）

已经越狱、装好 frida-server 的话，不用等打包：

```bash
frida -U -f com.atebits.Tweetie2 -l frida/twigalaxy-zh.js --no-pause
```

打开 X → TWiGalaxy，面板当场变中文（进程重启即失效，只用于预览）。词表与 deb 版同源。

## 构建

**手机上零工具（推荐）：** 工作流在 `ci/build-deb.yml`。在仓库网页版新建 `.github/workflows/build.yml` 并把该文件内容粘进去（或用有 `workflow` 权限的 token `git push`），之后 Actions 会自动生成词表、编译、打包，跑完在 Artifacts 里下 `TWIGalaxyZH-deb`（含 deb 与 dylib）。

**Mac 上：** `./build.sh`（需要 Xcode 命令行工具），产物在 `dist/`。

编译命令（与 workflow 一致）：

```bash
SDK=$(xcrun --sdk iphoneos --show-sdk-path)
xcrun --sdk iphoneos clang -arch arm64 -miphoneos-version-min=15.0 \
  -isysroot "$SDK" -fobjc-arc -O2 -dynamiclib \
  -framework Foundation -framework UIKit \
  -Wl,-install_name,@rpath/TWIGalaxyZH.dylib \
  -o TWIGalaxyZH.dylib TWIGalaxyZH.m TWZHTable.m
```

## 改词

- `tools/mk_table.py` 里的 `ZH` 字典 = 全部译文（改这里）
- `resources/extra.json` = 额外的补充词条（默认空 `{}`，可往里加）
- 改完跑 `python3 tools/mk_table.py`，它会生成 `TWZHTable.m`（编译用）和 `resources/zh-Hans.json`（对照用），两者都不入库，由构建步骤现生成

## 词表覆盖示例

| English | 中文 |
|---|---|
| Download media, avatars, and tweets as images in full quality. | 以原画质下载媒体、头像，并将推文保存为图片。 |
| Read anonymously, hide typing indicators, and manage XChat. | 匿名阅读、隐藏“正在输入”状态，并管理 XChat。 |
| Lock chats, hide ads, and control what's visible in search. | 锁定聊天、隐藏广告，并控制搜索结果中显示的内容。 |
| Alert Confirmation Before Following | 关注前显示确认提示 |
| Ghost Typing / Type without showing typing... | 隐身输入 / 输入时不显示“正在输入…” |
| Exact Follower Count | 精确粉丝数 |
| Keep Deleted Messages | 保留已删除消息 |
| Hide Users in Search | 在搜索结果中隐藏用户 |
| Requires an app restart to apply | 需要重启应用后生效 |
| Unlock XPremium | 解锁 X Premium |

## 备注

- 只翻译界面文案，不改 TWiGalaxy 的任何功能逻辑，不碰网络请求
- 与其它 UIKit 级汉化插件同时开可能互相覆盖，建议只留一个
- TWiGalaxy 版本更新后新增的英文条目会原样显示，往 `ZH` 里补一条即可
