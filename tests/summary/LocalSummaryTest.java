import net.micode.notes.tool.LocalSummary;

public class LocalSummaryTest {
    private static void expect(boolean condition, String name) {
        if (!condition) throw new AssertionError(name);
    }

    public static void main(String[] args) {
        expect(LocalSummary.summarize(null).isEmpty(), "null note");
        expect(LocalSummary.summarize("短便签").equals("短便签"), "short note");
        String text = "明天买水果和牛奶。" + repeat("这里是补充说明。", 8)
                + "明天买水果和牛奶，记得带购物袋。";
        String summary = LocalSummary.summarize(text);
        expect(summary.contains("明天买水果和牛奶"), "repeated topic selected");
        expect(!LocalSummary.summarize("<span>需要开会</span>").contains("<span>"),
                "markup stripped");
        expect(LocalSummary.summarize(repeat("记录重点事项。", 500)).length() <= 91,
                "long note bounded");
        System.out.println("LocalSummary: 5 passed");
    }

    private static String repeat(String value, int times) {
        StringBuilder result = new StringBuilder();
        for (int i = 0; i < times; i++) result.append(value);
        return result.toString();
    }
}
