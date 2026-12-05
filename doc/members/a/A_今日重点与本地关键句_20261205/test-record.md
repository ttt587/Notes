# PR #10 今日重点与本地关键句：设备验收记录

> 验收人：钟萱　日期：2026-12-05　设备：Android 模拟器（API 36）
>
> **结论：通过（11/11 项符合预期）**。今日重点入口、置顶便签展示、普通/回收站过滤、本地关键句来源、打开原便签、空态、横竖屏与中文界面均正常。
>
> 测试 APK 构建提交：`43694f62f03c0a5f73fde52c5613468fd3075c96`（PR #10 的构建修复提交）  
> APK SHA-256：`b5990db3d807cabbad83c8a627ec49ee2d2ed41f3b17491f08154f10d4aa7e83`  
> 代码修改/提交：无（仅新增本记录与截图）

## 一、测试对象与版本

| 项目 | 内容 |
| --- | --- |
| PR | #10 `Feature/today focus local summary` |
| 目标分支 | `feature/today-focus-local-summary` |
| PR 头提交 | `84dad59c9d54be4ecb25fbce0e6d99d83b3cae77`（`docs: document focus validation and add summary check`） |
| 测试 APK 构建提交 | `43694f62f03c0a5f73fde52c5613468fd3075c96`（`fix: escape apostrophe in today focus resource`） |
| APK 文件 | `build/outputs/apk/debug/Notes-debug.apk`，1,075,622 字节 |
| APK SHA-256 | `b5990db3d807cabbad83c8a627ec49ee2d2ed41f3b17491f08154f10d4aa7e83` |
| 应用版本 | versionName `0.1` / versionCode `1` |
| SDK | compileSdk 34 / targetSdk 34 / minSdk 14 |

### 1.1 构建与自动检查结果

在 PR 头 `84dad59` 上执行 `.\gradlew.bat clean assembleDebug lintDebug --console=plain`，**构建失败**，失败点为 `mergeDebugResources`：

```text
C:\...\res\values\pinning.xml:3:4: Failed to flatten XML for resource 'menu_today_focus'
with error: Invalid unicode escape sequence in string
...
Execution failed for task ':mergeDebugResources'.
```

根因是 `res/values/strings.xml` 中 `Today's Focus` 的英文撇号未转义（Android 字符串资源中需写作 `Today\'s Focus`）。该问题由苏可在构建修复提交 `43694f6` 中修正（仅一行改动）：

```diff
-    <string name="menu_today_focus">Today's Focus</string>
+    <string name="menu_today_focus">Today\'s Focus</string>
```

切换到 `43694f6` 后重新执行同一命令，结果：

- `assembleDebug`：成功，`BUILD SUCCESSFUL in 2m 1s`；
- `lintDebug`：成功，**0 error / 133 warning**；
- APK：1,075,622 字节，SHA-256 见上。

`43694f6` 与胡嘉豪记录的实际 APK 构建 SHA 一致，设备测试均使用该 APK。

原始构建日志见同目录 `build-84dad59-fail.log` 与 `build-43694f6-success.log`；数据库核对输出见 `db-check.txt`。

### 1.2 摘要边界测试

按 `doc/today-focus.md` 的命令编译并运行 `tests/summary/LocalSummaryTest`：

```text
LocalSummary: 5 passed
```

`LocalSummary` 在 `84dad59` 与 `43694f6` 上完全相同（后者只改字符串资源），因此该结果对测试 APK 有效。

## 二、测试环境

| 项目 | 内容 |
| --- | --- |
| 主机 | Windows 11（10.0.26200） |
| JDK | 21.0.8 |
| Gradle / AGP | Gradle 8.9 / Android Gradle Plugin 8.7.3 |
| Android SDK | compileSdk 34；平台工具与 build-tools 34 |
| 模拟器 AVD | `Medium_Phone`（google_apis_playstore，x86_64） |
| Android 版本 | API 36（Android 16） |
| 分辨率 | 1080×2400（竖屏）/ 2400×1080（横屏） |
| 内存 | 2 GB |
| 界面语言 | 默认 en-US；中文测试用应用级 `zh-CN` |
| 测试日期 | 2026-12-05 |

## 三、测试数据

| 编号 | 便签内容 | 状态 | 用途 |
| --- | --- | --- | --- |
| 1 | `Welcome to use MIUI notes!` | 普通、无提醒 | 首次启动自动生成，作为对照 |
| 2 | `Normal note alpha` | 普通、未置顶、无提醒 | 验证普通便签不进入今日重点 |
| 3 | `Pinned note beta` | 已置顶 | 验证置顶便签展示 |
| 4 | `Sentence one about the project schedule review. Sentence two about the budget review checklist. Sentence three about the project schedule review risks. Sentence four about the purchase report.`（192 字符，4 句） | 已置顶、无提醒 | 验证本地关键句与打开原便签 |
| 5 | `Trash note gamma` | 回收站（`parent_id=-3`） | 验证回收站便签不进入今日重点 |

准备方式：

- 1—4 均在模拟器上通过应用界面新建并保存；置顶通过列表长按进入多选、选中便签后点击 `PIN` 完成；
- 5 先在界面新建，随后停止应用，用 debug 包的 `run-as` 导出 `note.db`，将该行 `parent_id` 置为 `-3`（与同步模式下删除后进入回收站的状态一致），再推回并重启应用；
- 未修改应用源代码；数据库仅用于准备回收站这一测试状态。

数据库核对（节选，查询条件与 `showTodayFocus()` 一致）：

```text
模拟今日重点查询（type=0 且 parent_id<>-3 且 (pinned=1 或 now<=alert_date<=now+24h)）：
  _id=3  Pinned note beta        parent_id=0  pinned=1  alert_date=0
  _id=4  Sentence one ...        parent_id=0  pinned=1  alert_date=0

回收站便签：
  _id=5  Trash note gamma        parent_id=-3 pinned=0  alert_date=0

全部用户便签：1 Welcome、2 Normal、3 Pinned、4 长便签、5 回收站
摘要“Sentence three about the project schedule review risks.”是否为原文子串：True（起始位置 96）
```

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

### 5.1 入口与空态

![更多菜单中的 Today's Focus 入口](shots/01_menu.png)

*图 1　更多菜单第一项为“Today's Focus”，点击进入今日重点。*

![无置顶、无提醒时的空态 Toast](shots/02_empty_focus.png)

*图 2　空列表提示“No pinned or upcoming reminder notes”（截图时菜单关闭动画尚未结束，背景略暗，提示文案清晰）。*

### 5.2 测试数据与过滤

![两条置顶便签及置顶标记](shots/03_pinned_list.png)

*图 3　`Pinned note beta` 与长便签已置顶，列表显示星标，底部出现“Selected notes pinned”提示。*

![回收站处理前的四条便签](shots/04_all_notes_before_trash.png)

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

1. **PR 头无法直接构建（阻断项）**：`84dad59` 因 `Today's Focus` 撇号未转义导致 `mergeDebugResources` 失败。设备测试使用苏可的构建修复提交 `43694f6`；PR #10 合并前应确保该修复进入目标分支，否则主干构建会失败。
2. **置顶交互的既有问题**：长按便签进入多选后，顶部计数显示 `0 selected`，需再点击一次该条目才变为 `1 selected`，然后才能 `PIN`。本次两次置顶均复现该现象。该问题属于既有置顶交互（非今日重点代码），但会影响置顶便签的准备效率，建议后续单独修复。
3. **空态形式**：空列表使用 Toast 提示（约 2 秒），不是对话框；功能符合预期，但截图窗口较短。
4. **列表上限与摘要长度**：今日重点最多 12 条、摘要约 90 字，本次数据量未触发上限，未做压力验证。
5. **既有界面的中文残留**：英文界面下底部新建按钮仍显示“写便签”（既有图片资源），与本 PR 无关；中文界面下整体文案正常。
6. 测试期间仅新增 `doc/members/a/A_今日重点与本地关键句_20261205/` 下的记录与截图，未修改或提交代码。

## 七、SHA 与复核

```text
PR 头：            84dad59c9d54be4ecb25fbce0e6d99d83b3cae77
测试 APK 构建：    43694f62f03c0a5f73fde52c5613468fd3075c96
APK SHA-256：      b5990db3d807cabbad83c8a627ec49ee2d2ed41f3b17491f08154f10d4aa7e83
```

复核命令：

```powershell
# PR 头
git rev-parse origin/feature/today-focus-local-summary

# 测试 APK 构建提交
git rev-parse 43694f62f03c0a5f73fde52c5613468fd3075c96

# APK 校验
Get-FileHash build\outputs\apk\debug\Notes-debug.apk -Algorithm SHA256
```

说明：Git 提交标识源码版本，APK SHA-256 标识本次安装包；重新构建后 APK 哈希会变化，应以构建提交与构建时间为准。
