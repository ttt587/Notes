# 苏可：今日重点构建与自动检查验收材料

负责人：苏可（C）；汇总人：谭灿莹（组长）。

实际构建、自动检查和安装启动日期为 **2026-12-04**；材料复核、版本比对与入库整理日期为 **2026-12-07**。本次只增加验收材料，应用、资源、构建配置与测试代码不作修改。

## 1. 结论与证据索引

| 项目 | 实际结果 | 原始证据 |
| --- | --- | --- |
| 测试提交 | `43694f62f03c0a5f73fde52c5613468fd3075c96` | [原始环境与提交记录](evidence/environment-and-commit.log) |
| 合并后提交 | `e989f5898e6ff9f9e65abf73be9dbf329ee9919d` | [本次 Git 文件树比对](evidence/version-comparison.log) |
| 标准构建 | `BUILD SUCCESSFUL in 1m 7s`；40 个任务全部执行 | [完整构建日志](evidence/build-full.log) |
| lint | **0 error、133 warning** | [完整 HTML](evidence/lint-results-debug.html)、[原始 XML](evidence/lint-results-debug.xml) |
| 本地摘要测试 | **`LocalSummary: 5 passed`**；exit 0 | [运行输出](evidence/summary-test.log)、[编译输出](evidence/summary-compile.log) |
| 源码质量检查 | 8/8，`OK` | [原始输出](evidence/quality-source.log) |
| APK 签名验证 | `Verifies`；v1/v2 true；exit 0 | [apksigner 输出](evidence/apk-signature.log) |
| API 36 安装、冷启动 | `Success`、`Status: ok`、`LaunchState: COLD` | [安装启动完整输出](evidence/install-launch.log)、下方截图 |

以上原始文件与截图来自 12 月 4 日对 `43694f6` 的执行，复制入本目录时逐项 SHA-256 与保留的原文件核对一致。本轮没有重新构建并将新结果伪称原始结果。[证据校验清单](evidence/SHA256SUMS.txt) 用于核对公开材料的完整性。

## 2. 测试版本与合并版本的一致性

实际测试提交与合并后提交的 **完整 Git tree 相同**：

```text
测试提交：43694f62f03c0a5f73fde52c5613468fd3075c96
合并提交：e989f5898e6ff9f9e65abf73be9dbf329ee9919d
两者 tree：72ccc159fb5fbaa003da1c869e9d65e097b3d5af
git diff --exit-code 43694f6 e989f58：exit 0，无差异
```

2026-12-07 在获取最新远端后执行：

```powershell
git fetch origin develop
git rev-parse '43694f6^{tree}'
git rev-parse 'e989f58^{tree}'
git diff --exit-code 43694f6 e989f58
```

因此可以确认两提交中所有受 Git 跟踪的文件内容、路径及模式一致。这是 **版本内容核对**；实际构建 SHA 仍写 `43694f6`，不改写为 `e989f58`。它也不表示另一台电脑重新构建的 APK 必然拥有同一二进制哈希，因为签名与构建环境仍可能不同。

本材料分支从最新 `origin/develop` 的 `e989f58` 建立；与该基准相比，仅新增本目录的文档和验收证据，供组长决定最终提交与归档方式。

## 3. 构建环境与命令

| 项目 | 实际环境 |
| --- | --- |
| 宿主 | Windows / PowerShell |
| JDK / javac | 21.0.10 |
| AGP / Gradle | 8.7.3 / 8.9 |
| Android SDK Platform | API 34，Revision 3 |
| Android Build Tools | 34.0.0 |
| compileSdk / targetSdk / minSdk | 34 / 34 / 14 |
| 安装验证 AVD | Pixel_2，sdk_gphone64_x86_64，API 36，x86_64 |

标准构建命令：

```powershell
.\gradlew.bat clean assembleDebug lintDebug --console=plain
```

构建在干净的 `43694f6` 工作区执行，先 `clean` 后编译和 lint，没有使用旧 APK 替代构建产物；完整标准输出和错误输出保存在 `build-full.log`。Gradle 缓存使用本机已有可写目录，未修改仓库配置或 SDK 版本。

### lint 的独立统计

`build.gradle` 中已有 `abortOnError false`，所以“Gradle 成功”不能单独证明无 lint error。本次对实际生成的 XML 中 `<issue severity>` 独立计数，得到 **0 error、133 warning**；12 月 7 日整理时再次读取原报告，数量一致。

| 主要告警 | 数量 |
| --- | ---: |
| RtlHardcoded | 34 |
| ContentDescription | 26 |
| TypographyEllipsis | 15 |
| UnusedResources | 9 |
| StaticFieldLeak | 7 |
| InflateParams | 6 |
| ApplySharedPref | 5 |
| 其他 warning | 31 |
| 总计 | 133 |

未通过本轮修改关闭 lint 规则。JDK 21 编译 Java 8 的弃用提示保留在日志中；它未导致本次构建失败。133 个 warning 不能表述为“所有质量问题已解决”。

## 4. 摘要与源码检查

严格按 [功能说明](../../../today-focus.md) 的命令执行：

```powershell
javac --release 8 -encoding UTF-8 -d ../.work/summary-test src/net/micode/notes/tool/LocalSummary.java tests/summary/LocalSummaryTest.java
java -cp ../.work/summary-test LocalSummaryTest
# LocalSummary: 5 passed
```

编译和运行退出码均为 0。5 项覆盖空输入、短便签保持原文、重复主题选句、去除标记、长文本摘要长度上限。该功能是本地抽取式关键句，不调用大模型或网络；5 项是 **JVM 自动检查**，不是今日重点界面的设备验收项数。

另运行既有源码质量检查：

```powershell
python -m unittest discover -s tests/quality -p 'test_*.py' -v
# Ran 8 tests / OK
```

这 8 项属于 **源码检查**，与摘要 5 项、安装启动检查分开记录，不相加冒称为设备验收总数。

## 5. APK 来源与唯一标识

- 文件：`Notes-PR10-43694f6-debug.apk`。
- 构建提交：`43694f62f03c0a5f73fde52c5613468fd3075c96`。
- 大小：**1,075,625 bytes**。
- APK SHA-256：**`7030A44347C7FC9C617C81C7598C8527EBCDB2ACF5D837CD9574FE8EC6E1F671`**。
- 签名：SDK 34 `apksigner verify --verbose` 通过，v1/v2 true。

完整 APK 哈希另存为 [APK-SHA256.txt](APK-SHA256.txt)。本次材料 PR 不把 APK、签名私钥、缓存或本地 SDK 配置纳入源码仓库；APK 已随苏可交组长的压缩包单独提供。

此前钟萱记录中的 `b599…` 与本交付文件不同，不能仅凭“都来自 43694f6”认定二者逐字节相同；其来源需对应构建记录或使用统一 APK 重新确认。本报告只证明苏可交付的 `7030…` 文件来源，不代改其他组员的测试结果。

## 6. 实际安装与启动验证

安装的就是上述 `7030…` APK，设备为 API 36 的 Pixel_2 模拟器。关键原始结果：

```text
Performing Streamed Install
Success
Status: ok
LaunchState: COLD
Activity: net.micode.notes/.ui.NotesListActivity
TotalTime: 4775
WaitTime: 4990
ANDROID_RUNTIME=NONE
```

前台 Activity 为 `NotesListActivity`。日志先清空再启动和筛查，在该观察窗口中没有 AndroidRuntime 错误；不能由此推断长期运行或所有页面均无错误。

图 1：本 APK 实际安装后冷启动列表。

![API 36 安装后启动](evidence/api36-install-launch.png)

图 2：本 APK 的菜单正常显示 `Today's Focus`。

![今日重点菜单](evidence/today-focus-menu.png)

截图为 12 月 4 日现场导出，原始界面 XML 为 [main-ui.xml](evidence/main-ui.xml) 与 [menu-ui.xml](evidence/menu-ui.xml)。截图中的旧便签日期是专用模拟器保留的测试数据日期，不是本次 APK 的构建日期；本次材料没有修改图片内容。

## 7. 失败记录、修复与适用范围

原 `84dad59` 的 `menu_today_focus` 英文资源包含未转义单引号，SDK 34 AAPT2 报 `unescaped apostrophe in string`，导致资源编译失败。`43694f6` 仅增加单引号转义，显示文字不变；实际构建与安装通过，证据均对应修复后 SHA，而不是原失败提交。

本报告完成苏可负责的构建、lint、摘要检查、APK 来源及安装启动证据。今日重点 11 项界面检查、提醒筛选 8 项和各自截图仍以钟萱、胡嘉豪的独立记录为准；不把本报告的基本启动检查写成其他组员的完整设备验收，也不据此代组长作出合并决定。
