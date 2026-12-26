import os, re
OUT = "project/src/client/java/ru/buildmate/client"
os.makedirs(OUT, exist_ok=True)
F = {}
F["BuildMateGui.java"] = r'''
package ru.buildmate.client;
import net.minecraft.client.gui.Font;
import net.minecraft.client.gui.GuiGraphicsExtractor;
import net.minecraft.network.chat.Component;
public final class BuildMateGui {
    private BuildMateGui() { }
    public static boolean warm() { return BuildMateConfig.theme() == BuildMateConfig.Theme.WARM_STONE; }
    public static int dim()        { return 0xB00A0C10; }
    public static int panel()      { return warm() ? 0xF2201A14 : 0xF2171A20; }
    public static int panelInner() { return warm() ? 0xF02A221A : 0xF01F242C; }
    public static int bevelLight() { return warm() ? 0xFF5A4A36 : 0xFF3D4552; }
    public static int bevelDark()  { return warm() ? 0xFF120D08 : 0xFF0A0C10; }
    public static int gold()       { return warm() ? 0xFFFFD18B : 0xFFE8C87A; }
    public static int goldDim()    { return warm() ? 0xFFA8854E : 0xFF9C855A; }
    public static int text()       { return warm() ? 0xFFF4EBDD : 0xFFF2EEE4; }
    public static int muted()      { return warm() ? 0xFFC0AE97 : 0xFF9AA0AB; }
    public static int blue()       { return 0xFF7EC8E3; }
    public static int green()      { return 0xFF8DD58B; }
    public static int orange()     { return 0xFFFFB08B; }
    public static int red()        { return 0xFFE86A5E; }
    public static int purple()     { return 0xFFB07CE8; }
    public static int slotBg()     { return warm() ? 0xFF17120C : 0xFF12151B; }
    public static void panel(GuiGraphicsExtractor g, int x, int y, int w, int h) {
        g.fill(x, y, x + w, y + h, bevelDark());
        g.fill(x + 1, y + 1, x + w - 1, y + h - 1, panel());
        g.fill(x + 1, y + 1, x + w - 1, y + 2, bevelLight());
        g.fill(x + 1, y + 1, x + 2, y + h - 1, bevelLight());
    }
    public static void inset(GuiGraphicsExtractor g, int x, int y, int w, int h) {
        g.fill(x, y, x + w, y + h, bevelDark());
        g.fill(x + 1, y + 1, x + w - 1, y + h - 1, panelInner());
        g.fill(x + 1, y + h - 2, x + w - 1, y + h - 1, bevelLight());
        g.fill(x + w - 2, y + 1, x + w - 1, y + h - 1, bevelLight());
    }
    public static void accentLine(GuiGraphicsExtractor g, int x, int y, int w) {
        g.fill(x, y, x + w, y + 1, gold());
        g.fill(x, y + 1, x + w, y + 2, 0x33E8C87A);
    }
    public static void slot(GuiGraphicsExtractor g, int x, int y, int size) {
        g.fill(x, y, x + size, y + size, bevelDark());
        g.fill(x + 1, y + 1, x + size - 1, y + size - 1, slotBg());
        g.fill(x + 1, y + size - 2, x + size - 1, y + size - 1, bevelLight());
        g.fill(x + size - 2, y + 1, x + size - 1, y + size - 1, bevelLight());
    }
    public static void progressBar(GuiGraphicsExtractor g, int x, int y, int w, int h, float frac, int color) {
        g.fill(x, y, x + w, y + h, bevelDark());
        g.fill(x + 1, y + 1, x + w - 1, y + h - 1, slotBg());
        int fill = Math.round((w - 2) * Math.max(0f, Math.min(1f, frac)));
        if (fill > 0) {
            g.fill(x + 1, y + 1, x + 1 + fill, y + h - 1, color);
            g.fill(x + 1, y + 1, x + 1 + fill, y + 2, 0x55FFFFFF);
        }
    }
    public static String fit(Font font, String s, int maxWidth) {
        if (s == null) return "";
        if (font.width(s) <= maxWidth) return s;
        int ellW = font.width("…");
        StringBuilder b = new StringBuilder();
        for (int i = 0; i < s.length(); i++) {
            if (font.width(b.toString() + s.charAt(i)) + ellW > maxWidth) break;
            b.append(s.charAt(i));
        }
        return b + "…";
    }
    private static final String[] GLYPHS = {
        "11110 10001 10001 11110 10001 10001 11110",
        "10001 10001 10001 10001 10001 10001 01110",
        "11111 00100 00100 00100 00100 00100 11111",
        "10000 10000 10000 10000 10000 10000 11111",
        "11110 10001 10001 10001 10001 10001 11110",
        "10001 11011 10101 10101 10001 10001 10001",
        "01110 10001 10001 11111 10001 10001 10001",
        "11111 00100 00100 00100 00100 00100 00100",
        "11111 10000 10000 11110 10000 10000 11111"
    };
    public static int logoWidth(int scale) { return 9 * (5 * scale + scale) - scale; }
    public static void logo(GuiGraphicsExtractor g, int centerX, int y, int scale) {
        int x0 = centerX - logoWidth(scale) / 2;
        for (int pass = 0; pass < 2; pass++) {
            for (int li = 0; li < 9; li++) {
                String[] rows = GLYPHS[li].split(" ");
                int lx = x0 + li * (5 * scale + scale);
                for (int ry = 0; ry < 7; ry++) for (int rx = 0; rx < 5; rx++) {
                    if (rows[ry].charAt(rx) != '1') continue;
                    int px = lx + rx * scale, py = y + ry * scale;
                    if (pass == 0) {
                        g.fill(px + scale, py + scale, px + 2 * scale, py + 2 * scale, 0xFF0A0C10);
                    } else {
                        g.fill(px, py, px + scale, py + scale, 0xFFC6C6C6);
                        int bv = Math.max(1, scale / 3);
                        if (ry == 0 || rows[ry - 1].charAt(rx) != '1') g.fill(px, py, px + scale, py + bv, 0xFFF2F2F2);
                        if (rx == 0 || rows[ry].charAt(rx - 1) != '1') g.fill(px, py, px + bv, py + scale, 0xFFE4E4E4);
                        if (ry == 6 || rows[ry + 1].charAt(rx) != '1') g.fill(px, py + scale - bv, px + scale, py + scale, 0xFF5A5A5A);
                        if (rx == 4 || rows[ry].charAt(rx + 1) != '1') g.fill(px + scale - bv, py, px + scale, py + scale, 0xFF7A7A7A);
                    }
                }
            }
        }
    }
}
'''
F["BuildMateIcons.java"] = r'''
package ru.buildmate.client;
import net.minecraft.client.gui.GuiGraphicsExtractor;
public final class BuildMateIcons {
    private BuildMateIcons() { }
    public static final int BLUEPRINT = 0, SHULKER = 1, MOVE = 2, GEAR = 3, FOLDER = 4, REFRESH = 5, EYE = 6, CHECK = 7, CROSS = 8;
    private static final int K = 0xFF14161A, W = 0xFFF2EEE4, W2 = 0xFFD8D2C4, G = 0xFFE8C87A, G2 = 0xFF9C7B45,
        B = 0xFF7EC8E3, B2 = 0xFF3E6E82, P = 0xFFB07CE8, P2 = 0xFF6E4A9E, S = 0xFFA8ADB5, S2 = 0xFF5A606B,
        E = 0xFF8DD58B, E2 = 0xFF4E7E4C, R = 0xFFE86A5E;
    private static void px(GuiGraphicsExtractor g, int x, int y, int s, int gx, int gy, int gw, int gh, int c) {
        g.fill(x + gx * s, y + gy * s, x + (gx + gw) * s, y + (gy + gh) * s, c);
    }
    public static void draw(GuiGraphicsExtractor g, int icon, int x, int y, int s) {
        switch (icon) {
            case BLUEPRINT -> { px(g,x,y,s,2,1,12,14,K); px(g,x,y,s,3,2,10,12,W); px(g,x,y,s,3,2,10,1,W2);
                px(g,x,y,s,4,4,8,1,B); px(g,x,y,s,4,7,8,1,B); px(g,x,y,s,4,10,8,1,B);
                px(g,x,y,s,6,3,1,10,B2); px(g,x,y,s,9,3,1,10,B2); px(g,x,y,s,10,1,3,3,K); px(g,x,y,s,11,2,2,1,W2); }
            case SHULKER -> { px(g,x,y,s,2,3,12,12,K); px(g,x,y,s,3,4,10,3,P); px(g,x,y,s,3,7,10,7,P2);
                px(g,x,y,s,3,7,10,1,P); px(g,x,y,s,7,6,2,3,G); px(g,x,y,s,7,8,2,1,G2);
                px(g,x,y,s,4,11,2,2,P); px(g,x,y,s,10,11,2,2,P); }
            case MOVE -> { px(g,x,y,s,7,7,2,2,G); px(g,x,y,s,7,2,2,4,B); px(g,x,y,s,6,3,4,1,B); px(g,x,y,s,7,1,2,1,B);
                px(g,x,y,s,7,10,2,4,B); px(g,x,y,s,6,12,4,1,B); px(g,x,y,s,7,14,2,1,B);
                px(g,x,y,s,2,7,4,2,B); px(g,x,y,s,3,6,1,4,B); px(g,x,y,s,1,7,1,2,B);
                px(g,x,y,s,10,7,4,2,B); px(g,x,y,s,12,6,1,4,B); px(g,x,y,s,14,7,1,2,B); }
            case GEAR -> { px(g,x,y,s,6,1,4,2,S2); px(g,x,y,s,6,13,4,2,S2); px(g,x,y,s,1,6,2,4,S2); px(g,x,y,s,13,6,2,4,S2);
                px(g,x,y,s,3,3,10,10,K); px(g,x,y,s,4,4,8,8,S); px(g,x,y,s,4,4,8,1,S2); px(g,x,y,s,6,6,4,4,K);
                px(g,x,y,s,7,7,2,2,S2); px(g,x,y,s,2,2,2,2,S2); px(g,x,y,s,12,2,2,2,S2); px(g,x,y,s,2,12,2,2,S2); px(g,x,y,s,12,12,2,2,S2); }
            case FOLDER -> { px(g,x,y,s,2,3,5,2,G2); px(g,x,y,s,2,5,12,9,K); px(g,x,y,s,3,6,10,7,G);
                px(g,x,y,s,3,6,10,1,0xFFF4E3B0); px(g,x,y,s,3,12,10,1,G2); }
            case REFRESH -> { px(g,x,y,s,4,2,8,2,E); px(g,x,y,s,2,4,2,4,E); px(g,x,y,s,12,4,2,2,E); px(g,x,y,s,11,2,3,2,E2);
                px(g,x,y,s,12,1,2,4,E); px(g,x,y,s,4,12,8,2,E); px(g,x,y,s,12,8,2,4,E); px(g,x,y,s,2,10,2,2,E);
                px(g,x,y,s,2,11,3,4,E); px(g,x,y,s,2,11,2,2,E2); }
            case EYE -> { px(g,x,y,s,3,6,10,4,K); px(g,x,y,s,4,7,8,2,W); px(g,x,y,s,6,6,4,4,B2); px(g,x,y,s,7,7,2,2,K);
                px(g,x,y,s,2,7,1,2,K); px(g,x,y,s,13,7,1,2,K); px(g,x,y,s,4,5,8,1,K); px(g,x,y,s,4,10,8,1,K); }
            case CHECK -> { px(g,x,y,s,2,8,2,2,E2); px(g,x,y,s,3,9,2,2,E); px(g,x,y,s,4,10,2,2,E); px(g,x,y,s,5,11,2,2,E);
                px(g,x,y,s,6,10,2,2,E); px(g,x,y,s,7,9,2,2,E); px(g,x,y,s,8,8,2,2,E); px(g,x,y,s,9,7,2,2,E);
                px(g,x,y,s,10,6,2,2,E); px(g,x,y,s,11,5,2,2,E); px(g,x,y,s,12,4,2,2,E2); }
            case CROSS -> { for (int i = 0; i < 10; i++) { px(g,x,y,s,3+i,3+i,2,2,R); px(g,x,y,s,11-i,3+i,2,2,R); } }
            default -> { }
        }
    }
}
'''
F["BuildMateConfig.java"] = r'''
package ru.buildmate.client;
import java.io.IOException;
import java.io.InputStream;
import java.io.OutputStream;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.Properties;
public final class BuildMateConfig {
    public enum Theme { CLASSIC, WARM_STONE }
    private static final Path FILE = BuildMateFiles.root().resolve("settings.properties");
    private static Theme theme = Theme.CLASSIC;
    private static boolean tipsEnabled = true;
    private static boolean welcomeCompleted = false;
    private static boolean verificationEnabled = true;
    private static boolean onlyAvailable = false;
    private BuildMateConfig() { }
    public static void load() {
        try {
            Files.createDirectories(FILE.getParent());
            if (!Files.exists(FILE)) { save(); return; }
            Properties p = new Properties();
            try (InputStream in = Files.newInputStream(FILE)) { p.load(in); }
            try { theme = Theme.valueOf(p.getProperty("theme", "CLASSIC")); } catch (IllegalArgumentException e) { theme = Theme.CLASSIC; }
            tipsEnabled = Boolean.parseBoolean(p.getProperty("tipsEnabled", "true"));
            welcomeCompleted = Boolean.parseBoolean(p.getProperty("welcomeCompleted", "false"));
            verificationEnabled = Boolean.parseBoolean(p.getProperty("verificationEnabled", "true"));
            onlyAvailable = Boolean.parseBoolean(p.getProperty("onlyAvailable", "false"));
        } catch (IOException e) { System.err.println("[BuildMate] load settings: " + e.getMessage()); }
    }
    public static void save() {
        try {
            Files.createDirectories(FILE.getParent());
            Properties p = new Properties();
            p.setProperty("theme", theme.name());
            p.setProperty("tipsEnabled", Boolean.toString(tipsEnabled));
            p.setProperty("welcomeCompleted", Boolean.toString(welcomeCompleted));
            p.setProperty("verificationEnabled", Boolean.toString(verificationEnabled));
            p.setProperty("onlyAvailable", Boolean.toString(onlyAvailable));
            try (OutputStream out = Files.newOutputStream(FILE)) { p.store(out, "BuildMate settings"); }
        } catch (IOException e) { System.err.println("[BuildMate] save settings: " + e.getMessage()); }
    }
    public static Theme theme() { return theme; }
    public static boolean tipsEnabled() { return tipsEnabled; }
    public static boolean welcomeCompleted() { return welcomeCompleted; }
    public static boolean verificationEnabled() { return verificationEnabled; }
    public static boolean onlyAvailable() { return onlyAvailable; }
    public static void completeWelcome() { welcomeCompleted = true; save(); }
    public static void cycleTheme() { theme = theme == Theme.CLASSIC ? Theme.WARM_STONE : Theme.CLASSIC; save(); }
    public static void toggleTips() { tipsEnabled = !tipsEnabled; save(); }
    public static void toggleVerification() { verificationEnabled = !verificationEnabled; save(); BuildMateHologram.invalidateVerification(); }
    public static void toggleOnlyAvailable() { onlyAvailable = !onlyAvailable; save(); BuildMateHologram.invalidate(); }
}
'''
print("part1 ready")
for name, src in F.items():
    open(os.path.join(OUT, name), "w", encoding="utf-8").write(src.lstrip("\n"))
gp = "project/gradle.properties"
if os.path.exists(gp):
    t = open(gp, encoding="utf-8").read()
    t = re.sub(r"(?m)^mod_version=.*$", "mod_version=0.3.0", t)
    open(gp, "w", encoding="utf-8").write(t)
print("BuildMate sources written:", len(F))
