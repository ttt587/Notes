# 今日重点与本地关键句摘要

在便签列表的更多菜单点击“今日重点”，显示最多 12 条未删除的便签：已置顶，或未来 24 小时内有提醒。置顶便签优先，其他便签按提醒时间排列。点选便签可查看从正文提取的关键句，再打开原便签。

摘要完全在设备本地生成，不调用网络或大模型 API，也不保存新的摘要数据。算法是**抽取式文本排序**：分句后按句子长度与其他句子的连续字符重叠程度选一句代表原文。它不会生成新事实，不应在汇报中称为大模型摘要。短便签直接显示原文；最多读取前 4000 字、前 25 句，摘要不超过约 90 字。

实现涉及 `NotesListActivity.java`、`LocalSummary.java`、列表菜单与界面文案。纯 Java 边界检查位于 `tests/summary/LocalSummaryTest.java`。

## 复现与验收

```powershell
javac --release 8 -encoding UTF-8 -d ../.work/summary-test src/net/micode/notes/tool/LocalSummary.java tests/summary/LocalSummaryTest.java
java -cp ../.work/summary-test LocalSummaryTest
```

还需在配有 Android SDK 34 的环境执行 `./gradlew clean assembleDebug lintDebug`，并在专用模拟器检查：空列表、仅置顶、仅未来提醒、同时置顶和提醒、过期提醒、回收站过滤、点击摘要后打开原便签、横竖屏与中英文文案。记录实际提交 SHA、截图和结果后再合入 `develop`。
