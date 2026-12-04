# MiCode Notes 小组维护成果

本仓库是 [MiCode/Notes](https://github.com/MiCode/Notes) 的课程维护版本。`master` 保留原始项目；**小组最终代码位于 [`develop`](https://github.com/ttt587/Notes/tree/develop)**，请从该分支查看源码和验收材料。

## 四人工作与成果

| 成员 | 维护内容 | 提交记录与说明 |
| --- | --- | --- |
| 钟萱（A） | 编辑页实时字数显示 | [PR #3](https://github.com/ttt587/Notes/pull/3)、[阅读说明](doc/members/a/阶段1：兼容同步+实时字数显示功能/README.md) |
| 胡嘉豪（B） | 快捷提醒、时间边界与设备测试 | [PR #4](https://github.com/ttt587/Notes/pull/4)、[实现与测试](doc/members/b/README.md) |
| 苏可（C） | 统一构建、同步模块兼容修复与质量检查 | [PR #2](https://github.com/ttt587/Notes/pull/2)、[质量报告](docs/member-c/phase2-build-quality.md) |
| 组长 | 便签置顶、批量操作、排序与集成验收 | [PR #5](https://github.com/ttt587/Notes/pull/5)、[实现说明](doc/members/leader/phase-two-pinning.md) |

## 从哪里查看证据

- [最终整体验收](doc/members/c/final-acceptance/README.md)：基于 `a9f5e1f`，含构建结果、API 36 测试、9 张截图和已知限制。
- [置顶功能测试记录](doc/members/leader/test-record.md)、[提醒功能测试记录](doc/members/b/test-record.md)。
- [原始架构包图](组长工作包/原始架构包图.puml)、[用例图](组长工作包/用例图.puml)、[置顶设计类图](组长工作包/置顶功能设计类图.puml)。
- [自动检查源码](tests/)；在 Windows 上运行 `powershell -ExecutionPolicy Bypass -File tests/verify-final.ps1` 可生成本机检查记录。

验收脚本依次运行源码质量检查和 26 项提醒时间边界测试，并把每项日志与提交 SHA 写入仓库外的 `../.work/final-verification/`。加 `-Build` 才运行完整 Android 构建与 lint；如 Python 或 JDK 未加入 PATH，可传入 `-Python 'Python.exe 的完整路径'`、`-JavaHome 'JDK 目录'`。设备测试及截图仍须按下方说明在专用模拟器执行。

## 构建与验证

准备 JDK 21、Android SDK 34 和 Gradle Wrapper 依赖后，在仓库根目录运行：

```powershell
.\gradlew.bat clean assembleDebug lintDebug --console=plain
python -m unittest discover -s tests/quality -p 'test_*.py' -v
```

提醒时间边界及设备验收命令见 [提醒测试说明](tests/reminder/README.md) 和 [置顶测试说明](tests/pinning/README.md)。设备测试会创建测试便签，请使用专用模拟器。

## 最新改动的验收状态

最终整体验收报告针对 `a9f5e1f`。之后提醒标题改为显示实际设定时间；[苏可复核](doc/members/c/pr7-recheck/README.md)和[胡嘉豪独立场景复测](doc/reminder-header-recheck.md)均已提交，各自的测试 SHA、环境和 lint 数字分别记录。

实验功能“今日重点”与本地关键句摘要见[功能说明](doc/today-focus.md)。目前纯 Java 摘要检查已通过；完整 Android 构建和设备验收完成前，不将其计为已验收成果。该功能不调用大模型 API。

Google Tasks 远端同步依赖旧接口；现有验收只证明同步入口可打开，不宣称远端服务可用。完整限制见[最终验收报告](doc/members/c/final-acceptance/README.md)。
