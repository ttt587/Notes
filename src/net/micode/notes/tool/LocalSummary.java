package net.micode.notes.tool;

import java.util.ArrayList;
import java.util.List;

/** Deterministic, offline extractive summary. No note text leaves the device. */
public final class LocalSummary {
    private LocalSummary() { }

    public static String summarize(String content) {
        if (content == null || content.trim().length() == 0) return "";
        String clean = content.replaceAll("<[^>]+>", " ").replaceAll("\\s+", " ").trim();
        if (clean.length() > 4000) clean = clean.substring(0, 4000);
        if (clean.length() <= 90) return clean;
        String[] parts = clean.split("(?<=[。！？.!?；;])\\s*|(?<=。)|(?<=！)|(?<=？)");
        List<String> sentences = new ArrayList<String>();
        for (String part : parts) {
            String sentence = part.trim();
            if (sentence.length() > 3) sentences.add(sentence);
            if (sentences.size() == 25) break;
        }
        if (sentences.isEmpty()) return clean.substring(0, Math.min(90, clean.length())) + "…";
        int best = 0;
        double bestScore = -1;
        for (int i = 0; i < sentences.size(); i++) {
            String sentence = sentences.get(i);
            double score = Math.min(sentence.length(), 70) / 70.0;
            for (int j = 0; j < sentences.size(); j++) {
                if (i == j) continue;
                score += overlap(sentence, sentences.get(j));
            }
            if (score > bestScore) { bestScore = score; best = i; }
        }
        String selected = sentences.get(best);
        return selected.length() > 90 ? selected.substring(0, 90) + "…" : selected;
    }

    private static double overlap(String a, String b) {
        int shared = 0;
        for (int i = 0; i + 1 < a.length(); i++) {
            String pair = a.substring(i, i + 2);
            if (Character.isWhitespace(pair.charAt(0)) || Character.isWhitespace(pair.charAt(1))) continue;
            if (b.contains(pair)) shared++;
        }
        return (double) shared / Math.max(1, a.length() - 1);
    }
}
