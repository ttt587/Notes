# -*- coding: utf-8 -*-
"""《开源软件质量分析报告》正文（develop 35c22be 基线）。"""

from pathlib import Path

C = Path(r"C:\Users\zxdyx\Desktop\github\Notes\.work")
BLOCKS = []
B = BLOCKS.append


def p(text):
    B(("p", text))


def code(text):
    B(("code", text))


def table(caption, header, rows, widths):
    B(("table", caption, header, rows, widths))


def fig(path, caption, width=13.0):
    B(("fig", path, caption, width))


def h2(text):
    B(("h2", text))


def h3(text):
    B(("h3", text))


h2("待分析开源软件概述")

p("本次分析的软件为 MiCode Notes（中文名“小米便签”）开源版，包名 net.micode.notes，"
  "由 MIUI 团队于 2010—2011 年发起并贡献首批代码，现由 MiCode 社区维护，"
  "采用 Apache License 2.0 许可（见仓库根目录 NOTICE 文件），版本号为 0.1。"
  "该程序是 Android 平台上的轻量级便签应用，源码以 Java 编写，原始工程为 Eclipse ADT 结构；"
  "当前仓库已补充 Gradle 构建脚本，使用 AGP 8.7.3、Gradle 8.9、compileSdk 34、minSdk 14，"
  "未引入第三方依赖库。")

p("本次分析基线为 develop 分支的 35c22be（2026-12-07，已合并 PR #9、#10、#12—#14），"
  "而不是上一版报告使用的 1ede462。与上一版相比，代码新增了便签置顶、快捷提醒、"
  "今日重点与本地关键句摘要等功能，源码规模、行号与缺陷分布均已变化，因此本报告重新采集了"
  "全部度量、工具结果和人工证据。")

p("从功能上看，该应用提供以下能力：（1）文本便签的新建、编辑、删除与列表浏览；"
  "（2）文件夹的创建、重命名、删除与便签移动，并以“回收站”文件夹承接同步模式下的删除；"
  "（3）普通模式与清单（待办）模式切换，支持勾选、删除线与逐行编辑；"
  "（4）背景色与字号设置；（5）普通闹钟提醒与“2 小时后 / 明早 / 下周”快捷提醒；"
  "（6）便签置顶与置顶优先排序；（7）今日重点列表，以及基于本地文本的抽取式关键句；"
  "（8）2×2 与 4×4 桌面小部件；（9）全文搜索与结果高亮；（10）便签导出为文本；"
  "（11）通过 Google Tasks 双向同步，并支持通话记录便签。")

p("代码整体情况如下：src 目录下共有 43 个 Java 源文件，分布在 8 个程序包中，"
  "包含 43 个类与 8 个接口；物理行合计 10,955 行，其中代码行 7,980 行、注释行 1,544 行、"
  "空行 1,431 行，注释率约 14.1%；按方法签名统计共有 395 个方法，平均长度 15.0 行，"
  "最长方法 132 行；资源目录包含 44 个 XML 文件、65 个 PNG 图片和 14 个布局文件；"
  "tests 目录下有 20 个测试/校验文件，但默认 Gradle 构建不会执行这些测试。具体指标见表 1。")

table("表 1  代码规模与结构指标",
      ["指标", "数值", "说明"],
      [["Java 源文件", "43 个", "均位于 src/net/micode/notes 下"],
       ["程序包", "8 个", "data、model、tool、ui、widget、gtask.*"],
       ["类 / 接口", "43 / 8", "无枚举类型"],
       ["物理行", "10,955 行", "含注释与空行"],
       ["代码行", "7,980 行", "去除注释与空行后的有效行"],
       ["注释行", "1,544 行（14.1%）", "含块注释与行注释"],
       ["空行", "1,431 行", "—"],
       ["方法数", "395 个", "按方法签名启发式识别"],
       ["平均 / 最长方法", "15.0 行 / 132 行", "最长方法为 SqlNote.setContent"],
       ["布局 / 资源", "14 / 44 XML、65 PNG", "res 目录"],
       ["测试/校验文件", "20 个", "tests/ 下的 JVM、仪器与 Python 检查"]],
      [3.2, 4.6, 6.2])

p("按程序包统计（表 2），ui 包仍为最大模块，14 个文件共 4,526 行，占全部物理行的 41.3%，"
  "说明界面与交互逻辑仍集中在 Activity/Adapter 中；gtask.data 与 gtask.remote 合计 3,245 行"
  "（约 29.6%），构成同步子系统；data 与 model 合计 1,703 行（15.5%）；tool 包因新增"
  "ReminderScheduler、QuickReminder、LocalSummary 增至 1,176 行；widget 与 gtask.exception 规模较小。"
  "与上一版相比，data 包新增 NotePinning，tool 包新增 3 个类，ui 包行数从 4,224 增至 4,526。")

table("表 2  程序包结构与规模",
      ["程序包", "文件数", "物理行", "主要职责"],
      [["net.micode.notes.data", "5", "1,082", "数据库 Schema、ContentProvider、置顶、联系人查询"],
       ["net.micode.notes.model", "2", "621", "便签工作副本与增量保存"],
       ["net.micode.notes.tool", "7", "1,176", "资源映射、批量数据、提醒调度、摘要、备份导出"],
       ["net.micode.notes.ui", "14", "4,526", "列表、编辑、设置、提醒、今日重点等界面"],
       ["net.micode.notes.widget", "3", "239", "2×2 与 4×4 桌面小部件"],
       ["net.micode.notes.gtask.data", "6", "1,571", "同步节点模型与本地 JSON 适配"],
       ["net.micode.notes.gtask.remote", "4", "1,674", "Google Tasks 客户端、同步调度与后台服务"],
       ["net.micode.notes.gtask.exception", "2", "66", "同步异常类型"],
       ["合计", "43", "10,955", "—"]],
      [5.0, 1.6, 1.8, 6.2])

fig(C / "charts/fig1_packages.png", "图 1  各程序包的代码规模分布")

p("综上，当前代码约 1.1 万行，仍属中等规模 Android 应用；功能覆盖比上一版更完整，"
  "但界面层占比进一步提高，且新增了提醒调度、置顶与摘要等跨组件逻辑。"
  "这些变化既是本次重新分析的原因，也是后续设计评价需要重点考察的部分。")

h2("软件质量分析方法及工具")

h3("2.1 分析的软件质量要素")

p("参照 ISO/IEC 25010 质量模型，本报告仍从内部质量与外部质量两部分展开。"
  "内部质量关注编码风格、设计质量、复杂度、重复代码与文档；外部质量关注缺陷、"
  "安全风险、平台兼容性、国际化与无障碍、可测试性。与上一版相比，本次额外关注"
  "新增的提醒、置顶与摘要功能是否引入并发、资源和兼容性问题。具体要素见表 3。")

table("表 3  分析的软件质量要素",
      ["质量维度", "关注点", "主要证据来源"],
      [["内部质量：编码风格", "缩进、括号、命名、行长、注释、异常处理", "人工通读、PMD Code Style"],
       ["内部质量：设计质量", "模块化、信息隐藏、内聚与耦合、重复代码", "人工通读、PMD Design、CPD"],
       ["内部质量：复杂度", "方法长度、圈复杂度、认知复杂度、嵌套深度", "PMD 复杂度规则、人工核对"],
       ["外部质量：缺陷", "空指针、资源泄漏、状态误判、兼容性崩溃", "人工通读、Android Lint"],
       ["外部质量：安全", "权限、Intent、SQL 拼接、认证令牌", "Lint Security、人工通读"],
       ["外部质量：可用性", "国际化、无障碍、RTL、布局与文案", "Lint Accessibility/I18n"],
       ["可测试性", "测试代码、可注入性、构建可重复性", "tests/ 目录检查、构建验证"]],
      [4.2, 7.4, 3.0])

p("同时采用两类要素，是因为该项目既保留了 2010—2011 年的老代码（风格与异常处理问题多），"
  "又在近期的 PR 中加入了面向现代 Android 的提醒与通知逻辑（平台适配要求高）。"
  "只看风格会低估新代码的工程价值，只看工具又会漏掉业务语义缺陷，二者必须结合。")

h3("2.2 软件质量分析方法")

p("本报告采用“人工阅读为主、静态工具为辅、构建验证兜底”的组合方法。人工阅读用于理解"
  "业务语义、判断设计取舍并发现工具难以覆盖的逻辑缺陷；静态工具用于全量、可重复地统计"
  "风格、复杂度、重复与平台规则问题；构建验证用于确认代码在当代工具链下确实可以编译、打包。")

p("人工阅读按程序包分组推进：先读 data 与 model，理解新增的 PINNED 列、数据库 v5 升级与便签状态机；"
  "再读 tool 中的 NotePinning、ReminderScheduler、QuickReminder、LocalSummary，核对置顶、"
  "提醒调度与摘要算法；随后读 ui 与 widget，检查今日重点、快捷提醒、置顶入口与界面状态；"
  "最后读 gtask 与 tests，确认同步逻辑没有被新功能破坏。阅读覆盖全部 43 个源文件，"
  "重点方法逐行核对，并把发现记录为“文件:行号 + 代码片段 + 影响”的证据条目。")

p("工具分析分三步执行：第一步，用 PMD 7.30.0 的 7 个 Java 规则集对 src 全量扫描；"
  "第二步，用 PMD 内置 CPD 以最小 50 个 token 检测复制粘贴；第三步，用 Android Lint 31.7.3"
  "（由 AGP 8.7.3 调起）检查源码与资源。为排除大量风格与文档噪声，另做一次只含"
  "bestpractices、errorprone、design、multithreading、performance 五个规则集的“聚焦缺陷扫描”。"
  "本次还检查了 tests/ 下的 JVM、仪器与 Python 校验，但不把它们计入 Android 运行时验证。")

p("方法局限：默认 Gradle 构建不执行 tests/ 中的测试，也没有在真机或模拟器上做完整的动态回归；"
  "PMD 未提供 auxclasspath，部分依赖类型解析的规则未完全生效；Lint 只覆盖平台规则，"
  "无法判断业务语义；人工阅读虽覆盖全部文件，但对超长方法的理解仍可能有遗漏。"
  "因此本报告的结论以静态可验证的证据为限。")

h3("2.3 软件质量分析工具")

p("本报告使用的工具及版本见表 4。PMD 负责 Java 源码规则检查，CPD 负责重复代码检测，"
  "Android Lint 负责 Android 平台特有的正确性、安全性、性能、国际化与无障碍检查，"
  "自编 Python 脚本负责行数、方法、注释与包规模等基础度量。")

table("表 4  使用的分析工具",
      ["工具", "版本", "功能", "覆盖的质量维度"],
      [["PMD", "7.30.0", "Java 源码规则检查，支持 7 个规则集", "风格、设计、缺陷、性能、并发"],
       ["CPD", "7.30.0（随 PMD）", "基于 token 的复制粘贴检测", "重复代码"],
       ["Android Lint", "31.7.3（AGP 8.7.3）", "Android 源码与资源静态检查", "正确性、安全、性能、国际化、无障碍"],
       ["度量脚本", "Python 3", "统计文件、行数、方法、注释与包规模", "规模与结构"]],
      [3.0, 3.6, 5.2, 3.0])

p("模板提示可使用 SonarQube。本报告未采用，原因是本机没有 Docker 与可用的 SonarQube 服务，"
  "部署社区版需额外下载约 1 GB 服务端并长期占用内存；且 SonarQube 的 Java 分析需要较完整的"
  "编译类路径，而该工程依赖 Android framework。作为替代，PMD 覆盖了风格、设计与缺陷规则的主要部分，"
  "Android Lint 补充了 PendingIntent、通知权限、RTL、无障碍等平台规则，组合覆盖更贴切且可复现。")

p("各工具的能力边界也应说明：PMD 的 Code Style 与 Documentation 规则集偏严格，会产生大量"
  "“变量应可声明为 final”“缺少注释”之类的低风险提示；CPD 只按 token 序列匹配，无法区分"
  "合理复用与真正的复制粘贴；Android Lint 侧重平台约定，对业务逻辑错误无能为力。"
  "因此第 4 章会与第 3 章的人工结论相互印证，而不是简单罗列数字。")

h2("人工分析代码的质量情况")

p("本章基于对 43 个源文件、10,955 行代码的通读，从代码风格、代码设计、编程技能与"
  "代码质量问题四个方面给出结论。为便于核查，所有判断均给出文件名与行号；行号以 "
  "35c22be 版本为准。总体印象是：新增的提醒、置顶、摘要代码明显优于老代码，"
  "分层与测试意识更强；但界面层继续膨胀，若干老问题仍未修复。")

h3("3.1 代码风格")

p("Android/Java 项目通常以 Google Java Style 为基准：4 空格缩进、左大括号不换行（K&R 风格）、"
  "类名 UpperCamelCase、方法与变量 lowerCamelCase、常量全大写、单行不超过 100 字符、"
  "公共 API 配 Javadoc。以这些条目衡量，新增代码的完成度明显高于老代码，但全库仍不统一。")

p("（1）缩进与大括号基本统一。全部源文件均使用 4 空格缩进，左大括号紧跟语句；新增的 "
  "NotePinning、ReminderScheduler、QuickReminder、LocalSummary 都采用 final 工具类、"
  "私有构造器和较完整的 Javadoc，风格接近现代 Android 工程。例如 NotePinning 的类声明与"
  "批量更新逻辑（NotePinning.java:15—45）层次清晰，注释也说明了“在 Provider 侧重查类型与回收站”"
  "的原因：")
code("""public static int setPinned(ContentResolver resolver, Set<Long> ids,
        boolean pinned) throws RemoteException,
        OperationApplicationException {
    if (ids == null || ids.isEmpty()) {
        return 0;
    }
    ArrayList<ContentProviderOperation> operations = ...;
    // Recheck type and trash status in the provider,
    // not only in the UI.
    ...
}""")

p("（2）空格、符号与空行仍存在局部偏差。DataUtils.java:126 的“Cursor cursor =resolver.query”、"
  "DataUtils.java:133 的“if(cursor != null)”缺少空格；NoteEditActivity.java:414 的"
  "“int []location”数组声明不规范；NoteEditActivity.java:360、453 有多余的“};”分号。"
  "这些细节不影响编译，但与新代码的整洁风格形成反差。")

p("（3）命名总体规范，但拼写错误仍被公共 API 固化：ID_TEMPARAY_FOLDER、ID_TRASH_FOLER、"
  "TYPE_WIDGET_INVALIDE（Notes.java:34—45），checkPostion（NoteItemData.java:116），"
  "MIUI_FOLDER_PREFFIX（GTaskStringUtils.java:97），getTexAppearanceResource"
  "（ResourceParser.java:165）。新增代码没有继续引入这类拼写错误，说明新代码的命名意识更好。")

p("（4）注释与文档不均衡。全库注释率约 14.1%；新增类基本都有类级 Javadoc，"
  "而老 Activity 仍以中文行注释为主，部分文件还混入了“B 阶段一阅读标注 胡嘉豪 202430224010”"
  "之类的个人标注（DateTimePickerDialog.java:37、NoteWidgetProvider.java:47），"
  "使注释风格不统一。全库仍有 13 处 TODO/FIXME，PMD 的 CommentRequired 规则命中 845 次，"
  "说明公共 API 文档仍不足。")

p("结论：该代码库的“骨架”风格（缩进、括号、命名大小写）整体遵循 Google Java Style，"
  "新增代码的文档与封装意识更强；但空格、拼写、副作用分号、注释一致性等细节仍未统一，"
  "可评为“基本遵循、局部偏离”，且新老代码之间存在明显的风格断层。")

h3("3.2 代码设计")

p("（1）模块化有明显改进。新增的 NotePinning 放在 data 包，封装置顶的批量更新、类型与"
  "回收站校验；ReminderScheduler、QuickReminder、LocalSummary 放在 tool 包，分别负责"
  "提醒调度、快捷时间计算与本地摘要；NotesListActivity 只负责入口与展示。"
  "这种“把策略从 Activity 中抽出来”的做法，比上一版把逻辑全部堆在界面层更清晰，"
  "也让 tests/ 下的 JVM 与仪器测试可以单独验证算法。")

p("（2）仍存在反向依赖，且新增了一处。ReminderScheduler（tool）直接 import "
  "ui.AlarmAlertActivity 与 ui.AlarmReceiver（ReminderScheduler.java:23—24），"
  "使工具层依赖界面层；ResourceParser.java:23 仍 import ui.NotesPreferenceActivity；"
  "GTaskClient.java:33 仍 import ui.NotesPreferenceActivity。"
  "这说明分层只是目录上的分层，低层模块仍被迫感知界面实现，不利于复用与单元测试。")

p("（3）信息隐藏执行不彻底。新增类大多使用 final、私有构造器和私有字段，值得肯定；"
  "但 NoteEditActivity.HeadViewHolder 的四个字段仍为 public（NoteEditActivity.java:72—80），"
  "NotesListAdapter.AppWidgetAttribute 的 widgetId、widgetType 仍为 public 字段，"
  "SqlNote 仍把 17 个列索引常量全部声明为 public。调用方可以直接按序号取值，"
  "一旦查询投影调整，错误不会在编译期暴露。")

p("（4）界面层内聚度进一步下降。NoteEditActivity 单文件 1,178 行（上一版 1,090 行），"
  "NotesListActivity 1,134 行（上一版 995 行），两者合计 2,312 行，占 ui 包的一半以上。"
  "NoteEditActivity.initActivityState 93 行、NotesListActivity.showCreateOrModifyFolderDialog "
  "91 行、NotesListActivity.showTodayFocus 83 行；任何一处修改都可能牵动多个功能，"
  "属于典型的低内聚“上帝类”。")

p("（5）重复代码仍然存在。SqlNote.setContent（SqlNote.java:229—360）132 行内按字段重复了"
  "20 段“取值—比较—写入 diff—更新字段”的代码；GTaskClient 的 createTask、createTaskList、"
  "commitUpdate（GTaskClient.java:363—434）是同一套 JSON 组装模板的三次复制；"
  "NotesListActivity.exportNoteToText 的三个结果分支仍各写一遍 AlertDialog 构建。"
  "CPD 共检出 16 个重复块、209 行重复，重复率约 2.6%，绝对量不大，但集中在同步与批量操作路径上。")

p("（6）设计模式的使用更成熟，但代价仍在。新增代码使用静态工具类（ReminderScheduler、"
  "QuickReminder、LocalSummary、NotePinning）、不可变常量（NotePinning.SORT_ORDER）、"
  "批量 ContentProviderOperation 与 Provider 侧重查，都是合理的工程选择。"
  "问题在于 GTaskManager、BackupUtils 仍是“单例 + 持有 Activity/Context”的组合："
  "GTaskManager.java:64—66、109—111 把 Activity 存入静态实例，BackupUtils.java:42—49 "
  "把 Context 存入单例，生命周期长于界面，存在泄漏风险。")

p("结论：新增功能把策略从 Activity 中抽出，模块化与可测试性优于上一版；"
  "但反向依赖、公共字段、界面层膨胀与单例持有 Context 仍然存在。按“模块化、信息隐藏、"
  "高内聚、低耦合”四项原则衡量，可评为“部分遵循，较上一版有所改善”。")

h3("3.3 编程技能")

p("新增代码中有多处体现较高工程技能的实现，尤其在提醒调度、置顶事务与本地摘要方面。")

p("（1）提醒调度统一到 ReminderScheduler。它用同一套 PendingIntent 身份完成设置、取消与"
  "开机恢复；在 Android 12+ 上先检查 canScheduleExactAlarms()，有权限时用 "
  "setExactAndAllowWhileIdle，没有权限时降级到 setAndAllowWhileIdle，并捕获权限被撤销的"
  "SecurityException（ReminderScheduler.java:40—57）。同时为 PendingIntent 加 "
  "FLAG_IMMUTABLE，为通知建立 channel，并在 AlarmReceiver 中校验“当前提醒是否仍有效”，"
  "避免已取消/已改期的广播弹出旧提醒。这些细节说明作者理解 Android 12/13 的限制：")
code("""if (canScheduleExactly(context)) {
    try {
        manager.setExactAndAllowWhileIdle(
                AlarmManager.RTC_WAKEUP, date, alarm);
        return;
    } catch (SecurityException revokedWhileScheduling) {
        Log.w(TAG, "Exact alarm access changed; "
                + "using the documented inexact fallback");
    }
}
manager.setAndAllowWhileIdle(
        AlarmManager.RTC_WAKEUP, date, alarm);""")

p("（2）置顶用批量事务并在 Provider 侧重查。NotePinning.setPinned 把多条更新组装为 "
  "ContentProviderOperation，再用 applyBatch 一次提交；每条更新都带 "
  "TYPE=NOTE AND PARENT_ID<>TRASH 的选择条件，避免 UI 状态过期导致误置顶回收站或文件夹。"
  "这比在 Activity 中逐条 update 更安全，也减少了 IPC 次数。")

p("（3）时间计算与摘要算法可测试。QuickReminder 用 Calendar 按设备时区计算“2 小时后、"
  "明早 9 点、7 天后”，并保留本地时钟时间；LocalSummary 采用确定性的抽取式算法："
  "先按中英文标点分句，再按句长与相邻句的二元字符重叠度打分，最多读取前 4,000 字、前 25 句，"
  "摘要不超过约 90 字，不调用网络或大模型。tests/summary/LocalSummaryTest 与 "
  "tests/reminder/QuickReminderTest 为这些纯逻辑提供了 JVM 边界测试。")

p("（4）数据库与测试基础设施同步演进。NotesDatabaseHelper 把 DB_VERSION 升到 5，"
  "在 v4→v5 中新增 PINNED 列（NotesDatabaseHelper.java:33、325—329），并保留 v1 重建、"
  "v2/v3 迁移与触发器重建路径；tests/ 下新增了 pinning、reminder 的仪器测试、"
  "summary/reminder 的 JVM 测试和 Python 源码质量检查，说明团队已开始用可重复的测试约束新功能。")

p("结论：新增的提醒、置顶、摘要与测试代码体现出较高的 Android 工程技能，"
  "部分实现（精确闹钟降级、Provider 侧重查、确定性摘要）可以作为该项目的正面案例；"
  "但 AsyncTask、Apache HttpClient、PreferenceActivity 等老技术仍大量存在，"
  "整体技术栈呈“新老并存”状态。")

h3("3.4 代码质量问题")

p("本轮人工阅读整理了 14 类仍可复现的问题，列于表 5。需要说明的是，上一版报告中的"
  "若干缺陷已经在本轮修复：PendingIntent 的可变性标志、GTaskSyncService 的空 intent、"
  "DateTimePickerDialog 的 24 小时制分支、DataUtils 的空结果 Cursor、AlarmReceiver 的"
  "后台启动 Activity、通知权限缺失等，均已在当前代码中处理。表 5 只列仍未解决的问题。")

table("表 5  人工阅读发现的主要质量问题",
      ["编号", "问题", "位置", "影响", "来源"],
      [["1", "搜索词直接编译为正则", "NoteEditActivity.java:950", "含“[”等字符时崩溃", "人工"],
       ["2", "小部件记录重复时提前 return", "NoteWidgetProvider.java:93—97", "其余小部件不刷新", "人工"],
       ["3", "insert 返回 URI 未判空、-1 判断无效", "Note.java:53—64", "NPE；死代码", "人工"],
       ["4", "新建 data 成功后仍返回 null", "Note.java:181—250", "保存结果被误判失败", "人工"],
       ["5", "Cursor 在空结果分支未关闭", "Contact.java:57—71", "资源泄漏", "人工"],
       ["6", "getType 返回 null", "NotesProvider.java:300—302", "ContentProvider 契约破坏", "人工"],
       ["7", "手工替换 SQL 中的 ?", "NotesProvider.java:289—293", "注入/转义风险", "人工"],
       ["8", "单例持有 Activity", "GTaskManager.java:64—66、109—111", "内存泄漏", "Lint/人工"],
       ["9", "单例持有 Context", "BackupUtils.java:42—49、124", "内存泄漏", "人工"],
       ["10", "绑定过程中移动共享 Cursor", "NoteItemData.java:113—137", "列表错位风险", "人工"],
       ["11", "空 JSON 仍继续解析", "Task.java:178—186", "空指针", "人工"],
       ["12", "用菜单标题文本判断同步状态", "NotesListActivity.java:972", "状态判断脆弱", "人工"],
       ["13", "UI 线程 prepare/start MediaPlayer", "AlarmAlertActivity.java:111—125", "ANR/卡顿", "人工"],
       ["14", "同步入口缺少同步保护", "GTaskManager.java:114—121", "并发重复同步", "人工"]],
      [1.0, 4.4, 4.8, 3.2, 1.6])

p("上述问题可按成因归为三类。第一类是空值与资源生命周期：getNewNoteId 没有处理 insert 返回 null，"
  "pushIntoContentResolver 成功插入后仍返回 null，Contact 在空结果时漏关 Cursor，都属于"
  "“路径覆盖不全”的典型。第二类是契约与状态判断：getType 返回 null、用菜单标题判断是否在同步、"
  "Task 对空 JSON 只记日志不返回，都会让调用方在异常路径上做出错误假设。第三类是并发与生命周期："
  "GTaskManager 的 mSyncing 检查与置位不是原子操作，且单例持有 Activity；AlarmAlertActivity "
  "在 UI 线程 prepare/start MediaPlayer，长音频或慢存储时可能阻塞主线程。")

p("异常处理仍不规范：全库有 42 处 printStackTrace()，AlarmAlertActivity.playAlarmSound 的"
  "四个 catch 块都只打印堆栈（AlarmAlertActivity.java:114—125）；PMD 的 PreserveStackTrace "
  "规则命中 22 次。虽然 tests/ 下已有测试，但默认构建不运行它们，回归保障仍弱于代码规模应有的水平。")

h2("工具分析代码的质量情况")

p("本章给出 PMD、CPD 与 Android Lint 的扫描结果。所有扫描均针对 35c22be 的 src 与 res，"
  "构建环境为 JDK 21、Gradle 8.9、AGP 8.7.3；assembleDebug 与 lintDebug 均成功，"
  "说明下述结论不是“无法构建”造成的误报。")

h3("4.1 分析结果总览")

p("三类工具的总体结果见表 6。PMD 全部规则集报告 4,064 项，其中风格类 2,409 项、文档类 886 项，"
  "合计占 81.0%；剔除风格与文档后的聚焦扫描报告 769 项，其中优先级 1（高）18 项、"
  "优先级 2（较高）11 项。CPD 在最小 50 token 下检出 16 个重复块，折合 209 行重复代码，"
  "重复率约 2.6%。Android Lint 报告 133 项，全部为 Warning，Error/Fatal 为 0。")

table("表 6  工具分析结果总览",
      ["工具/配置", "扫描范围", "结果", "说明"],
      [["PMD（7 个规则集）", "43 个文件、7,980 代码行", "4,064 项", "含风格与文档类提示"],
       ["PMD（5 个缺陷规则集）", "同上", "769 项（P1 18、P2 11）", "排除风格与文档噪声"],
       ["CPD（最小 50 token）", "同上", "16 块、209 行、2.6%", "以 token 序列匹配"],
       ["Android Lint 31.7.3", "源码与资源", "133 项（0 Error、133 Warning）", "平台规则检查"],
       ["构建验证", "assembleDebug / lintDebug", "均成功", "APK 与报告已生成"]],
      [4.4, 4.6, 3.0, 2.6])

h3("4.2 PMD 与 CPD 分析结果")

p("PMD 全量结果按规则集分布如图 2 所示。Code Style 以 2,409 项居首，主要来自 "
  "LocalVariableDeclarationShouldBeAtStartOfBlock（714）、MethodArgumentCouldBeFinal（447）、"
  "LocalVariableCouldBeFinal（447）、LongVariable/ShortVariable（331）等；Documentation 886 项"
  "几乎全部是 CommentRequired；Design 386 项、Best Practices 217 项、Error Prone 111 项、"
  "Performance 38 项、Multithreading 17 项。风格与文档类合计占比约 81%，说明不加筛选时"
  "PMD 的输出会被低风险提示淹没。")

fig(C / "charts/fig2_pmd_rulesets.png", "图 2  PMD 全部规则集问题分布（4,064 项）")

p("聚焦缺陷扫描的 769 项中，Top 规则为 LawOfDemeter 92 项、ImmutableField 56 项、"
  "AccessorMethodGeneration 55 项、PublicMemberInNonPublicType 55 项、AvoidDeeplyNestedIfStmts 39 项、"
  "CyclomaticComplexity 34 项、LooseCoupling 33 项、ConstantsInInterface 31 项、"
  "CognitiveComplexity 28 项、NullAssignment 27 项、PreserveStackTrace 22 项。"
  "其中复杂度与嵌套类规则与人工阅读的结论一致：NotesProvider.query、SqlData.setContent、"
  "SqlNote.setContent 等方法的圈复杂度为 15—16，SqlNote 类总圈复杂度 102（最高方法 52）。")

table("表 7  PMD 聚焦扫描主要规则",
      ["规则", "数量", "含义", "典型位置"],
      [["LawOfDemeter", "92", "违反迪米特法则（链式/跨对象访问）", "NotesDatabaseHelper.java:202"],
       ["ImmutableField", "56", "字段可声明为 final", "SqlData.java:58"],
       ["AccessorMethodGeneration", "55", "内部类访问外部私有成员，编译器生成访问器", "NotesListActivity 内部类"],
       ["PublicMemberInNonPublicType", "55", "非公有类型中暴露公有成员", "NotesListActivity.ModeCallback"],
       ["AvoidDeeplyNestedIfStmts", "39", "if 嵌套过深", "SqlData.java:165"],
       ["CyclomaticComplexity", "34", "圈复杂度超过阈值（10）", "NotesProvider.java:89（16）"],
       ["LooseCoupling", "33", "使用实现类型而非接口", "Contact.java:29"],
       ["ConstantsInInterface", "31", "在接口中定义常量", "Notes.java:64"],
       ["CognitiveComplexity", "28", "认知复杂度超过阈值（15）", "SqlData.java:147（16）"],
       ["PreserveStackTrace", "22", "包装异常时丢失原始堆栈", "SqlData.java:160"]],
      [4.2, 1.2, 5.6, 3.6])

p("CPD 的结果仍集中在同步与批量操作层。16 个重复块中，最大一块 24 行、161 个 token，"
  "位于 GTaskManager.java 的 296 与 431 行附近，是“查询便签—遍历游标—执行同步动作”的同一套模板"
  "在 syncContent 与 syncFolder 中各写一遍；DataUtils.java:63 与 103 是批量删除/移动的重复模板；"
  "Task.java:132 与 TaskList.java:100、Task.java:284 与 TaskList.java:188 分别是 JSON 异常处理与"
  "JSON 读取模板的复制。重复率虽只有 2.6%，但重复发生在高风险路径上，修改一处而漏改另一处"
  "就可能造成行为不一致。")

table("表 8  CPD 检出的主要重复块",
      ["重复行数", "token 数", "位置 A", "位置 B", "重复内容"],
      [["24", "161", "GTaskManager.java:296", "GTaskManager.java:431", "查询并遍历游标的同步模板"],
       ["20", "138", "DataUtils.java:63", "DataUtils.java:103", "批量删除/移动模板"],
       ["23", "94", "Task.java:132", "TaskList.java:100", "JSON 异常处理模板"],
       ["20", "94", "Task.java:284", "TaskList.java:188", "JSON 字段读取模板"],
       ["13", "96", "SqlNote.java:236", "SqlNote.java:299", "JSON 字段映射模板"]],
      [1.8, 1.8, 4.0, 4.0, 3.0])

h3("4.3 Android Lint 分析结果")

p("Android Lint 报告 133 项，全部为 Warning，没有 Error/Fatal。按类别分布如图 3 所示："
  "国际化与双向文本 34 项、无障碍 29 项、性能 27 项、正确性 20 项、排版 15 项、"
  "消息类 3 项、可用性 2 项、国际化 2 项、图标 1 项。与上一版相比，PendingIntent 可变性、"
  "通知权限、广播注册等会直接导致崩溃的 Error 已被清零，这是本轮质量改进最明显的部分。")

fig(C / "charts/fig3_lint.png", "图 3  Android Lint 问题类别分布（133 项）")

p("剩余 Warning 中，RtlHardcoded 34 项、ContentDescription 26 项、TypographyEllipsis 15 项、"
  "UnusedResources 9 项、StaticFieldLeak 7 项、InflateParams 6 项、ApplySharedPref 5 项、"
  "UseCompoundDrawables 4 项。StaticFieldLeak 与人工发现的单例持有 Activity/Context 对应；"
  "RtlHardcoded、ContentDescription 说明国际化和无障碍仍未系统处理；"
  "ApplySharedPref 提示仍有 commit() 在主线程同步写盘。")

table("表 9  Android Lint 主要问题类别",
      ["类别", "数量", "代表性问题 ID", "说明"],
      [["国际化：双向文本", "34", "RtlHardcoded", "使用 left/right 而非 start/end"],
       ["无障碍", "29", "ContentDescription、ClickableViewAccessibility", "图片缺少描述、点击区域不可访问"],
       ["性能", "27", "InflateParams、Overdraw、UseCompoundDrawables", "布局与绘制开销"],
       ["正确性", "20", "StaticFieldLeak、SetTextI18n", "生命周期与硬编码文本"],
       ["可用性：排版", "15", "TypographyEllipsis", "省略号写法不统一"],
       ["正确性：消息", "3", "PluralsCandidate", "复数资源未使用"],
       ["可用性 / 国际化", "4", "MissingTranslation、RedundantLabel", "翻译与标签冗余"],
       ["安全", "0", "—", "本轮无 Security 类问题"]],
      [3.4, 1.4, 6.0, 3.8])

h3("4.4 工具与人工分析结论对照")

p("把两条证据链对照起来看，可以得到三点结论。第一，工具与人工在“复杂度、Context 泄漏、"
  "异常处理”上高度一致：PMD 的 CyclomaticComplexity/CognitiveComplexity、Lint 的 "
  "StaticFieldLeak、PMD 的 PreserveStackTrace，分别印证了人工标记的长方法、单例、异常处理问题。"
  "第二，工具补充了人工容易忽略的“面”：RTL 34 项、无障碍 29 项、排版 15 项，这些不影响主功能，"
  "但直接影响国际化与可用性。第三，人工补充了工具无法覆盖的“点”：搜索词正则、insert 返回值、"
  "菜单标题判断、MediaPlayer 主线程调用等业务逻辑缺陷，均需要理解代码语义才能发现。")

p("与上一版报告相比，当前代码在兼容性与缺陷维度明显改善：Lint 的 2 个 Fatal、9 个 Error 已清零，"
  "PendingIntent、通知权限、空 intent 等问题被修复；但代码规模增加 653 行，PMD 聚焦问题从 705 增至 769，"
  "CPD 重复行从 208 增至 209，说明新增功能也带来了新的复杂度。")

table("表 10  两版分析的关键指标对比",
      ["指标", "上一版（1ede462）", "当前（35c22be）", "变化"],
      [["Java 文件 / 类", "39 / 39", "43 / 43", "+4"],
       ["物理行 / 代码行", "10,302 / 7,425", "10,955 / 7,980", "+653 / +555"],
       ["PMD 聚焦问题", "705", "769", "+64"],
       ["CPD 重复块 / 行", "16 / 208", "16 / 209", "+1 行"],
       ["Lint Error / Warning", "11 / 131", "0 / 133", "Error 清零"]],
      [4.2, 4.0, 4.0, 2.4])

p("综合两类证据，对当前代码库的质量评分如表 11 所示（1 分最低，5 分最高）。")

table("表 11  质量维度评分",
      ["维度", "评分", "主要依据"],
      [["可靠性", "3", "Lint 0 Error；但仍有空指针、Cursor 泄漏与并发风险"],
       ["安全性", "3", "权限较克制；仍有 SQL 手工拼接、令牌拼接 URL、备份明文"],
       ["可维护性", "2", "两个千行 Activity、重复代码、反向依赖、命名拼写错误"],
       ["可测试性", "3", "新增 JVM/仪器/Python 测试；默认构建不执行"],
       ["兼容性", "3", "PendingIntent/通知/精确闹钟已适配；minSdk 14 跨度大"],
       ["文档", "3", "新增类 Javadoc 较完整；公共 API 与架构说明仍不足"]],
      [3.0, 1.6, 10.0])

p("据此建议优先处理以下五类问题：（1）修复搜索词正则、insert 判空、Contact Cursor 关闭、"
  "Task 空 JSON 等确定性缺陷；（2）把 GTaskManager、BackupUtils 的 Context 改为 Application Context，"
  "并给同步入口加锁；（3）按“列表、编辑、提醒、置顶、今日重点”拆分两个千行 Activity，"
  "同时消除 tool/gtask 对 ui 的反向依赖；（4）把 tests/ 下的测试接入 CI 或 Gradle 任务，"
  "至少覆盖提醒边界、置顶过滤与摘要算法；（5）统一处理 RTL、无障碍与硬编码文案，降低 Lint 存量。")

p("最后说明结果的可复现性：分析在 Windows 11、JDK 21.0.8、Gradle 8.9、AGP 8.7.3 环境下完成，"
  "基线为 develop 的 35c22be；PMD 7.30.0 使用 7 个规则集与 java-8 语言级别，CPD 最小 token 为 50，"
  "Lint 通过 gradlew lintDebug 触发。原始 CSV/XML/JSON 与图表脚本保存在工作目录 .work/raw 与 .work/charts，便于复核。")
