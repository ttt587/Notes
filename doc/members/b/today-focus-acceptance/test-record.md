# 胡嘉豪：今日重点提醒筛选设备验收

> 材料入库整理：2026-12-07。提交到 `develop` 的材料 PR；基线为 `e989f5898e6ff9f9e65abf73be9dbf329ee9919d`（已合入 PR #10）。以下结果仍对应 12 月 4 日实际测试的 `43694f6` APK，未对当前 develop 重新执行设备测试。

> 版本证据补充日期：2026-12-07；设备实测日期仍为 2026-12-04。本次只复核材料，没有重跑设备测试。
> 实际测试提交 SHA：`43694f62f03c0a5f73fde52c5613468fd3075c96`。
> 实际安装 APK SHA-256：`7030a44347c7fc9c617c81c7598c8527ebcdb2acf5d837cd9574fe8ec6e1f671`。
> “24 小时内、超过 24 小时、过期、取消提醒、置顶与提醒共存”等全部 8 项结果和 11 张截图均对应以上同一交付 APK。
> 逐项与逐图映射见 [版本与证据确认](版本与证据确认.md)、[8 项记录](8项提醒筛选记录.csv)及[11 张截图清单](11张截图版本清单.csv)。旧 84dad59 仅为最初构建失败/只读源码基线，不是本轮设备验收 APK 的版本。

胡嘉豪（202430224010）。2026-12-04，Asia/Shanghai。**本次 8 项观察均符合预期，0 项失败，11 张本轮新截图。** 仅验收本人负责的提醒筛选，不代替其他组员的构建、摘要界面或组长最终验收。

## 实际测试版本与环境

| 项目 | 实际值 |
| --- | --- |
| 实际 APK 构建 SHA | `43694f62f03c0a5f73fde52c5613468fd3075c96` |
| 来源 | 苏可提供的 `Notes-PR10-43694f6-debug.apk`；资源修复 [PR #11](https://github.com/ttt587/Notes/pull/11)，功能 [PR #10](https://github.com/ttt587/Notes/pull/10) |
| APK SHA-256 | `7030a44347c7fc9c617c81c7598c8527ebcdb2acf5d837cd9574fe8ec6e1f671` |
| 哈希核对 | 独立 APK、苏可 ZIP 内 APK、设备实际安装 base.apk 三者字节哈希一致 |
| 设备 | B 专用 `b-reminder-api36` / `emulator-5556`；Android 16（API 36）x86_64，1080×1920 |
| 语言与时区 | 简体中文 zh-CN；Asia/Shanghai，24 小时制 |
| 执行时间 | 2026-12-04 14:32 安装；14:34–14:41 采集本轮功能截图 |
| 本人操作环境 | Windows 10.0.26300；ADB 来自 `E:/Sdk/platform-tools` |
| 设备验收时的源码操作 | 12 月 4 日未修改、未提交代码；当时本地只读检出为旧基线 84dad59，读取修复提交确认 src 无差异；没有重新编译交付 APK。12 月 7 日本材料分支基于最新 develop，仅提交文档和证据 |

[实际安装哈希与设备来源](evidence/installed-apk-provenance.json)。苏可提供的 JDK21/SDK34 构建、lint 0 error/133 warning、摘要 5 passed 属于其构建记录，不计作本人的设备测试结果。

## 便签与实际提醒时间

以首轮重点列表 14:39:57 的状态为准。时间均为北京时间，毫秒字段来自设备实际 `note.db`，不是按标题猜测。

| 用例 / note_id | 实际便签标题 | 提醒本地时间 | alert_date 毫秒 | pinned | parent_id |
| --- | --- | --- | --- | --- | --- |
| B1 / 2 | B1－IN－24H | 2026-12-04 16:34:00 | `1796373240000` | 0 | 0 |
| B2 / 3 | B2－OVER－24H | 2026-12-11 14:35:00 | `1796970900000` | 0 | 0 |
| B3 / 4 | B3－EXPIRED | 2026-12-04 13:38:08 | `1796362688000` | 0 | 0 |
| B4 / 8 | B4－TRASH－I－N24H | 2026-12-04 16:38:00 | `1796373480000` | 0 | -3 |
| B5 / 6 | B－5PIN－AND－REMIND | 2026-12-04 16:35:00 | `1796373300000` | 1 | 0 |
| B6 / 7 | B6－NO－REMINDER | 未设置（0） | `0` | 0 | 0 |

`parent_id=-3` 为本项目回收站标记；0 为根目录。截图标题中的全角连字符及部分标点位置来自模拟器输入法，记录以 note_id 对应，不修改原截图文字。[初始实际数据库记录](evidence/03-initial-fixtures.json)。

## 逐项结果与截图

| 场景 | 实际观察 | 结果与证据 |
| --- | --- | --- |
| 未来 24 小时内，未置顶、未删除 B1 | 首轮重点列表中出现一次 | 通过；[提醒时间](evidence/screenshots/B1-IN-24H-editor.png)、[首轮列表](evidence/screenshots/04-initial-today-focus.png) |
| 超过 24 小时，未置顶 B2 | 提醒为 12月11日；首轮及刷新后均不在重点列表 | 通过；[提醒时间](evidence/screenshots/B2-OVER-24H-editor.png)、[首轮列表](evidence/screenshots/04-initial-today-focus.png) |
| 已过期 B3 | 编辑页显示“已过期”；重点列表不包含它 | 通过；[过期状态](evidence/screenshots/02-expired-record-editor.png)、[首轮列表](evidence/screenshots/04-initial-today-focus.png) |
| 未来 24 小时内但已在回收站 B4 | 提醒时间仍在未来，parent_id=-3；重点列表不包含它 | 通过；[原提醒时间](evidence/screenshots/B4-TRASH-IN-24H-editor.png)、[数据库记录](evidence/03-initial-fixtures.json)、[首轮列表](evidence/screenshots/04-initial-today-focus.png) |
| 置顶且未来提醒 B5 | 首轮排在 B1 前面，只显示一行，未因满足两条条件重复 | 通过；[原提醒时间](evidence/screenshots/B5-PIN-AND-REMIND-editor.png)、[首轮列表](evidence/screenshots/04-initial-today-focus.png) |
| 无提醒、未置顶 B6 对照 | alert_date=0；重点列表不包含它 | 通过；[无提醒便签](evidence/screenshots/B6-NO-REMINDER-editor.png)、[首轮列表](evidence/screenshots/04-initial-today-focus.png) |
| 取消未置顶 B1 的提醒后刷新 | 在编辑页真实点击“删除提醒”，时间字段变 0；返回列表重新打开“今日重点”，只剩 B5 | 通过；[取消后编辑页](evidence/screenshots/05-B1-cancelled-editor.png)、[刷新后列表](evidence/screenshots/06-after-B1-cancelled-focus.png)、[数据库](evidence/06-after-B1-cancelled.json) |
| 取消置顶 B5 的提醒后刷新 | 时间字段变 0、置顶仍为 1；刷新后仍保留一行，仅有置顶星标，提醒时钟标记消失 | 通过；[取消后编辑页](evidence/screenshots/07-B5-cancelled-editor.png)、[刷新后列表](evidence/screenshots/08-after-B5-cancelled-focus.png)、[数据库](evidence/08-after-B5-cancelled.json) |

这里的“刷新”指返回便签主列表后，重新从更多菜单打开“今日重点”，从而重新执行查询。没有把关闭前的旧对话框当作刷新结果。置顶便签取消提醒后仍保留符合“置顶或未来 24 小时提醒”的规则。

## 数据准备与实际覆盖范围

未来提醒 B1/B2/B4/B5 均通过真实编辑页的“提醒我”快捷项设置，B5 置顶及两次取消提醒均通过真实界面操作。未使用代码直接调用 `showTodayFocus()`，每次列表结果来自应用的真实菜单。

过期 B3 先在 UI 创建，再在应用停止时仅将其 alert_date 设置为过去时间。回收站 B4 先在 UI 创建并设置未来提醒，再在应用停止时设置现有回收站字段 parent_id=-3，保留提醒时间。未登录同步的本地“删除”会物理删除记录，因此另准备回收站状态来独立验证过滤；不声称已验证 Google Tasks 同步删除路径。[过期数据来源](evidence/expired-fixture-provenance.json)、[回收站数据来源](evidence/trash-fixture-provenance.json)。上述操作仅作用于专用模拟器测试数据库，不是项目源码修改。

本轮验证代表性的 2 小时、1 周、过去时间和取消后的状态，没有测试恰好 24 小时端点、真实闹钟触发、同步服务或其他组员负责的横竖屏/摘要长文本场景。不能据此直接判定 PR #10 的全部设备验收完成或决定合并。

## 三轮实际重点列表

首次：`[6, 2]`，即置顶＋提醒 B5、两小时提醒 B1。

![首次重点列表](evidence/screenshots/04-initial-today-focus.png)

取消 B1 后：`[6]`，B1 已移除，B5 仍有提醒。

![取消未置顶提醒后](evidence/screenshots/06-after-B1-cancelled-focus.png)

再取消 B5 提醒后：`[6]`，B5 仅因置顶保留，时钟标记消失。

![取消置顶便签提醒后](evidence/screenshots/08-after-B5-cancelled-focus.png)

[结构化实际结果](evidence/results.json)保留各轮实际 UI 标签、便签 ID 与数据库对应关系；[证据哈希清单](evidence/sha256.csv)逐文件关联本次实际构建 SHA。11 张截图均为本轮 ADB 原始截图字节，没有沿用苏可的启动截图或旧 84dad59 截图。

旧 SHA 84dad59 的构建阻塞已由队友交付的修复 APK 解除，旧阻塞记录作为历史留存，不是本次结论。调试签名不同导致首次覆盖安装拒绝；已先备份旧测试 APK 与数据，再仅在 B 专用模拟器重装本包。备份保存在本机，不包含在交付压缩包中。
