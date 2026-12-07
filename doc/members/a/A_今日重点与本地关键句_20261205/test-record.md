# PR #10 今日重点与本地关键句：设备验收记录

> 验收人：钟萱　复测日期：2026-12-07　设备：Android 模拟器（API 36）
>
> **结论：通过（11/11 项符合预期）**。本记录的全部截图与结论均来自苏可交付的 APK（SHA-256 `7030…`），并已核对设备内安装包哈希与交付文件一致。
>
> 测试 APK 构建提交：`43694f62f03c0a5f73fde52c5613468fd3075c96`  
> 交付 APK SHA-256：`7030a44347c7fc9c617c81c7598c8527ebcdb2acf5d837cd9574fe8ec6e1f671`  
> 代码修改/提交：无（本次仅更新记录与截图，提交方式由组长决定）

## 一、版本来源与更正说明

### 1.1 本次验收使用的版本

| 项目 | 内容 |
| --- | --- |
| PR | #10 `Feature/today focus local summary` |
| 目标分支 | `feature/today-focus-local-summary` |
| PR 头提交 | `84dad59c9d54be4ecb25fbce0e6d99d83b3cae77`（直接构建失败，见 1.2） |
| 测试 APK 构建提交 | `43694f62f03c0a5f73fde52c5613468fd3075c96`（苏可构建修复提交，对应 PR #11） |
| 交付 APK 文件 | `Notes-PR10-43694f6-debug.apk.1`（苏可提供，1,075,625 字节） |
| 交付 APK SHA-256 | `7030a44347c7fc9c617c81c7598c8527ebcdb2acf5d837cd9574fe8ec6e1f671` |
| 设备内 base.apk | 安装后从 `/data/app/.../base.apk` 拉取，SHA-256 同为 `7030a443…`，确认装的是交付包 |
| 应用版本 | versionName `0.1` / versionCode `1`（minSdk 14 / targetSdk 34） |

苏可的交付记录、构建日志、lint 报告、摘要测试日志与签名日志已随本记录保存在 `suke-delivery/` 目录；其中构建结果为 `BUILD SUCCESSFUL in 1m 7s`，lint `0 Error / 133 Warning`，`LocalSummary: 5 passed`，源码检查 `Ran 8 tests / OK`。

### 1.2 对上一版记录的更正

2026-12-05 的初版记录使用了我**本地从 `43694f6` 重新构建**的 APK，其 SHA-256 为 `b5990db3…`，与苏可交付的 `7030…` 不同。

- 这是我的执行错误：把“同一提交”当成了“同一个 APK”，没有先索取并核对苏可的交付包；
- 初版的 11 张截图和结论只对 `b599…` 本地包有效，不能作为苏可交付包的验收证据；
- 本版已用苏可交付的 `7030…` 包在清空模拟器后重新完成全部检查，并替换了全部截图；`b599…` 的构建日志保留在 `build-43694f6-success.log`，仅作本地预检对照，不再作为验收材料。

### 1.3 构建阻塞说明

PR 头 `84dad59` 执行 `.\gradlew.bat clean assembleDebug lintDebug --console=plain` 会在 `mergeDebugResources` 失败，原因是 `res/values/strings.xml` 的 `Today's Focus` 撇号未转义。苏可的 `43694f6` 已修复该问题（仅一行：`Today\'s Focus`），PR #11 目标为 PR #10 的功能分支；合并前需先合入该修复，否则目标分支无法构建。

原始日志：`build-84dad59-fail.log`（PR 头失败）与 `suke-delivery/build-full.log`（修复后成功）。

## 二、测试环境

| 项目 | 内容 |
| --- | --- |
| 主机 | Windows 11（10.0.26200） |
| 设备测试工具链 | JDK 21.0.8、Gradle 8.9、AGP 8.7.3、Android SDK 34 |
| 模拟器 AVD | `Medium_Phone`（google_apis_playstore，x86_64） |
| Android 版本 | API 36（Android 16） |
| 分辨率 | 1080×2400（竖屏）/ 2400×1080（横屏） |
| 内存 | 2 GB |
| 界面语言 | 默认 en-US；中文测试使用应用级 `zh-CN` |
| 安装时间 | 2026-12-07 02:45:12（设备时间） |
| 复测日期 | 2026-12-07 |

模拟器在安装前执行了 `-wipe-data` 清空，避免旧调试签名的 `b599…` 安装包干扰；安装后通过 `pm path` + 拉取 `base.apk` 校验哈希，确认运行的是 `7030…` 包。

## 三、测试数据

| 编号 | 便签内容 | 状态 | 用途 |
| --- | --- | --- | --- |
| 1 | `Welcome to use MIUI notes!` | 普通、无提醒 | 首次启动自动生成，作为对照 |
| 2 | `Normal note alpha` | 普通、未置顶、无提醒 | 验证普通便签不进入今日重点 |
| 3 | `Pinned note beta` | 已置顶 | 验证置顶便签展示 |
| 4 | `Sentence one about the project schedule review. Sentence two about the budget review checklist. Sentence three about the project schedule review risks. Sentence four about the purchase report.`（192 字符，4 句） | 已置顶、无提醒 | 验证本地关键句与打开原便签 |
| 5 | `Trash note gamma` | 回收站（`parent_id=-3`） | 验证回收站便签不进入今日重点 |

准备方式：

- 1—4 均在模拟器上通过应用界面新建并保存；置顶通过列表长按进入多选、再点一次条目选中后点击 `PIN` 完成；
- 5 先在界面新建，随后停止应用，用 debug 包的 `run-as` 导出 `note.db`，将该行 `parent_id` 置为 `-3`（与同步模式下删除后进入回收站的状态一致），再推回并重启应用；
- 空态截图需要“无置顶、无提醒”的状态：在数据准备完成后，临时将 3、4 的 `pinned` 置 0，截取空态 Toast 后恢复为 1；数据库改动仅在模拟器内，未修改应用代码。

数据库核对（查询条件与 `showTodayFocus()` 一致）：

```text
模拟今日重点查询：
  _id=3  Pinned note beta        parent_id=0  pinned=1
  _id=4  Sentence one ...        parent_id=0  pinned=1

回收站便签：
  _id=5  Trash note gamma        parent_id=-3 pinned=0

摘要“Sentence three about the project schedule review risks.”是否为原文子串：True（起始位置 96）
```

原始输出见 `db-check.txt`。

## 四、检查项与结果

| 序号 | 检查项 | 预期结果 | 实际结果 | 判定 |
| --- | --- | --- | --- | --- |
| 1 | 今日重点入口 | 更多菜单出现“Today's Focus / 今日重点”，可打开 | 菜单第一项，点击后弹出今日重点 | 通过 |
| 2 | 空列表 | 无置顶、无 24 小时内提醒时给出空态提示 | Toast `No pinned or upcoming reminder notes`，未弹出空列表 | 通过 |
| 3 | 置顶便签展示 | 列表有置顶标记；今日重点条目带 ★ | 列表显示星标；今日重点两条均带 `★` | 通过 |
| 4 | 普通便签过滤 | `Normal note alpha` 不进入今日重点 | 今日重点只有 2 条置顶便签，无普通便签 | 通过 |
| 5 | 回收站过滤 | `Trash note gamma` 不进入今日重点 | 移入回收站后列表消失，今日重点仍只有 2 条 | 通过 |
| 6 | 长便签关键句 | 显示原文中的一句，不生成新内容 | 显示 `Sentence three about the project schedule review risks.`，为原文第 3 句 | 通过 |
| 7 | 关键句来源 | 摘要文本必须来自原文 | 与原文子串逐字一致（起始位置 96） | 通过 |
| 8 | 打开原便签 | 从摘要打开同一篇长便签 | 打开后为 192 字符全文，与长便签完全一致 | 通过 |
| 9 | 竖屏 | 今日重点 2 条，布局正常 | 2 条，标题、条目、背景列表正常 | 通过 |
| 10 | 横屏 | 旋转后今日重点布局正常、条目不丢 | 2 条，弹窗居中，背景列表随横屏重排 | 通过 |
| 11 | 中文界面 | 菜单、标题、按钮均为中文 | 便签 / 今日重点 / 本地关键句 / 打开便签 / 取消 | 通过 |

## 五、截图记录

以下 11 张截图均来自苏可交付的 `7030…` APK（2026-12-07 复测）。

### 5.1 入口与空态

![更多菜单中的 Today's Focus 入口](shots/01_menu.png)

*图 1　更多菜单第一项为“Today's Focus”，点击进入今日重点。*

![无置顶、无提醒时的空态 Toast](shots/02_empty_focus.png)

*图 2　空列表提示“No pinned or upcoming reminder notes”（临时取消置顶后截取，随后恢复置顶）。*

### 5.2 测试数据与过滤

![置顶便签及置顶标记](shots/03_pinned_list.png)

*图 3　`Pinned note beta` 已置顶，列表显示星标。*

![回收站处理前的新建便签](shots/04_all_notes_before_trash.png)

*图 4　处理前列表：长便签、`Pinned note beta`、`Trash note gamma`、`Normal note alpha`（另有欢迎便签）。*

![回收站便签从列表消失](shots/05_list_after_trash.png)

*图 5　`Trash note gamma` 的 `parent_id` 改为 -3 后，列表不再显示该便签；今日重点随后验证不含它。*

### 5.3 今日重点与本地关键句

![今日重点（竖屏）](shots/06_focus_portrait.png)

*图 6　今日重点仅列出两条置顶便签，均带 ★；普通便签、回收站便签、欢迎便签均未出现。*

![本地关键句](shots/07_key_sentence.png)

*图 7　长便签的“Offline key sentence”为原文第 3 句，未生成新事实。*

![打开原便签](shots/08_opened_note.png)

*图 8　点击“Open note”后打开长便签全文（192 字符），与原文一致。*

### 5.4 横屏与中文界面

![今日重点（横屏）](shots/09_focus_landscape.png)

*图 9　旋转到横屏后今日重点仍为 2 条，弹窗与背景列表布局正常。*

![中文界面今日重点](shots/10_focus_zh.png)

*图 10　应用级 `zh-CN` 下菜单与标题为“今日重点”，条目仍带 ★。*

![中文界面本地关键句](shots/11_summary_zh.png)

*图 11　中文界面下标题为“本地关键句”，按钮为“取消 / 打开便签”。*

## 六、发现与备注

1. **PR 头无法直接构建（阻断项）**：`84dad59` 因 `Today's Focus` 撇号未转义导致 `mergeDebugResources` 失败；设备测试使用苏可 `43694f6` 修复提交构建的交付 APK。合并 PR #10 前需先合入 PR #11 的修复。
2. **APK 版本核对**：本次安装前清空模拟器，安装后从设备拉取 `base.apk`，其 SHA-256 与苏可交付文件一致（`7030…`），排除“装错包/旧包残留”。
3. **置顶交互**：置顶仍采用“长按进入多选→再点一次条目选中→PIN”的既有操作；该交互未作为本 PR 的缺陷，但会影响准备效率，建议后续单独优化。
4. **空态形式**：空列表使用 Toast 提示（约 2 秒），不是对话框；空态截图在临时取消置顶后拍摄，随后已恢复置顶状态。
5. **列表上限与摘要长度**：今日重点最多 12 条、摘要约 90 字，本次数据量未触发上限，未做压力验证。
6. **既有界面的中文残留**：英文界面下底部新建按钮仍显示“写便签”（既有图片资源），与本 PR 无关；中文界面下整体文案正常。
7. 本次仅更新 `doc/members/a/A_今日重点与本地关键句_20261205/` 下的记录、截图与证据，未修改或提交代码。

## 七、SHA 与复核

```text
PR 头：              84dad59c9d54be4ecb25fbce0e6d99d83b3cae77
测试 APK 构建提交：  43694f62f03c0a5f73fde52c5613468fd3075c96
交付 APK SHA-256：   7030a44347c7fc9c617c81c7598c8527ebcdb2acf5d837cd9574fe8ec6e1f671
设备内 base.apk：    7030a44347c7fc9c617c81c7598c8527ebcdb2acf5d837cd9574fe8ec6e1f671
```

复核命令：

```powershell
# PR 头与构建提交
git rev-parse origin/feature/today-focus-local-summary
git rev-parse 43694f62f03c0a5f73fde52c5613468fd3075c96

# 交付 APK 校验
Get-FileHash "C:\Users\zxdyx\Desktop\Notes-PR10-43694f6-debug.apk.1" -Algorithm SHA256

# 设备内安装包校验
adb shell pm path net.micode.notes
# 将上述路径拉出后计算 SHA-256
```

设备安装信息、苏可构建证据与数据库核对分别见 `device-install-info.txt`、`suke-delivery/`、`db-check.txt`。
