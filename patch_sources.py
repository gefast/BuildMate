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
F["BuildMateBlockModels.java"] = r'''
package ru.buildmate.client;
import net.minecraft.client.Minecraft;
import net.minecraft.client.renderer.block.dispatch.BlockStateModel;
import net.minecraft.client.renderer.block.dispatch.BlockStateModelPart;
import net.minecraft.client.renderer.texture.TextureAtlasSprite;
import net.minecraft.client.resources.model.geometry.BakedQuad;
import net.minecraft.core.Direction;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.resources.Identifier;
import net.minecraft.util.RandomSource;
import net.minecraft.world.level.block.Block;
import net.minecraft.world.level.block.state.BlockState;
import net.minecraft.world.level.block.state.properties.Property;
import org.joml.Vector3fc;
import java.util.ArrayList;
import java.util.Collection;
import java.util.HashMap;
import java.util.List;
import java.util.Map;
import java.util.Optional;
public final class BuildMateBlockModels {
    public record Quad(float[] pos, float[] uv, float shade) { }
    private static final Map<String, List<Quad>> CACHE = new HashMap<>();
    private static final List<Quad> EMPTY = List.of();
    private static final int MAX_CACHE = 2048;
    private BuildMateBlockModels() { }
    public static void clear() { CACHE.clear(); }
    public static void warm(Collection<String> states) {
        for (String state : states) {
            if (state == null || CACHE.containsKey(state)) continue;
            if (CACHE.size() >= MAX_CACHE) CACHE.clear();
            CACHE.put(state, resolve(state));
        }
    }
    public static List<Quad> quads(String state) { return CACHE.getOrDefault(state, EMPTY); }
    private static List<Quad> resolve(String stateString) {
        try {
            String base = stateString;
            String props = null;
            int bracket = stateString.indexOf('[');
            if (bracket >= 0 && stateString.endsWith("]")) {
                base = stateString.substring(0, bracket);
                props = stateString.substring(bracket + 1, stateString.length() - 1);
            }
            Identifier id = Identifier.tryParse(base);
            if (id == null) return EMPTY;
            Block block = BuiltInRegistries.BLOCK.getOptional(id).orElse(null);
            if (block == null) return EMPTY;
            BlockState state = block.defaultBlockState();
            if (props != null && !props.isBlank()) {
                for (String pair : props.split(",")) {
                    int eq = pair.indexOf('=');
                    if (eq <= 0) continue;
                    Property<?> property = block.getStateDefinition().getProperty(pair.substring(0, eq).trim());
                    if (property != null) state = applyProperty(state, property, pair.substring(eq + 1).trim());
                }
            }
            BlockStateModel model = Minecraft.getInstance().getModelManager().getBlockStateModelSet().get(state);
            if (model == null) return EMPTY;
            List<BlockStateModelPart> parts = new ArrayList<>();
            model.collectParts(RandomSource.create(), parts);
            List<BakedQuad> baked = new ArrayList<>();
            for (BlockStateModelPart part : parts) {
                baked.addAll(part.getQuads(null));
                for (Direction d : Direction.values()) baked.addAll(part.getQuads(d));
            }
            List<Quad> result = new ArrayList<>(baked.size());
            for (BakedQuad q : baked) result.add(prepare(q));
            return List.copyOf(result);
        } catch (RuntimeException e) {
            System.err.println("[BuildMate] model resolve: " + stateString + " " + e);
            return EMPTY;
        }
    }
    @SuppressWarnings({"unchecked", "rawtypes"})
    private static BlockState applyProperty(BlockState state, Property property, String value) {
        Optional optional = property.getValue(value);
        if (optional.isPresent()) return state.setValue(property, (Comparable) optional.get());
        return state;
    }
    private static Quad prepare(BakedQuad quad) {
        float[] pos = new float[12];
        float[] uv = new float[8];
        TextureAtlasSprite sprite = quad.materialInfo().sprite();
        float u0 = sprite.getU0(), u1 = sprite.getU1(), v0 = sprite.getV0(), v1 = sprite.getV1();
        boolean atlasSpace = true;
        for (int i = 0; i < 4; i++) {
            Vector3fc p = quad.position(i);
            pos[i * 3] = p.x(); pos[i * 3 + 1] = p.y(); pos[i * 3 + 2] = p.z();
            long packed = quad.packedUV(i);
            float u = Float.intBitsToFloat((int) (packed & 0xFFFFFFFFL));
            float v = Float.intBitsToFloat((int) (packed >>> 32));
            uv[i * 2] = u; uv[i * 2 + 1] = v;
            float eps = 1.0e-4f;
            if (u < u0 - eps || u > u1 + eps || v < v0 - eps || v > v1 + eps) atlasSpace = false;
        }
        if (!atlasSpace) {
            for (int i = 0; i < 4; i++) {
                uv[i * 2] = u0 + Math.max(0f, Math.min(1f, uv[i * 2])) * (u1 - u0);
                uv[i * 2 + 1] = v0 + Math.max(0f, Math.min(1f, uv[i * 2 + 1])) * (v1 - v0);
            }
        }
        return new Quad(pos, uv, shadeFor(quad.direction()));
    }
    private static float shadeFor(Direction d) {
        if (d == null) return 0.9f;
        return switch (d) {
            case UP -> 1.0f;
            case DOWN -> 0.55f;
            case NORTH, SOUTH -> 0.82f;
            case EAST, WEST -> 0.68f;
        };
    }
}
'''
F["BuildMateHologram.java"] = r'''
package ru.buildmate.client;
import net.minecraft.core.BlockPos;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.block.state.BlockState;
import java.io.IOException;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.HashSet;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Set;
import java.util.TreeMap;
public final class BuildMateHologram {
    private static final Map<Path, Instance> ACTIVE = new LinkedHashMap<>();
    private static Path focused;
    private static List<Voxel> cachedSnapshot = List.of();
    private static List<Overlay> cachedOverlays = List.of();
    private static boolean dirty = true;
    private static Object worldIdentity;
    private static Map<String, Long> availability = Map.of();
    private static int availabilityTicker;
    private static final int SWEEP_BUDGET_PER_TICK = 6000;
    private static final int MAX_VERIFY_VOLUME = 4_000_000;
    private BuildMateHologram() { }
    public record Voxel(int x, int y, int z, String state, float alpha) { }
    public record Overlay(int x, int y, int z, int kind) { }
    public record Progress(int correct, int total, int wrong, int extra) {
        public float fraction() { return total <= 0 ? 0f : (float) correct / (float) total; }
    }
    private record Transformed(int x, int y, int z, String id, String state) { }
    private static final class Instance {
        final Path file;
        final BuildMateSchematicReader.Blueprint blueprint;
        int x, y, z, rotation;
        int layer = -1;
        float opacity = 0.45f;
        boolean visible = true;
        boolean locked;
        boolean transformDirty = true;
        List<Transformed> transformed = List.of();
        int minX, minY, minZ, sizeX, sizeY, sizeZ;
        Map<Long, String> expected = Map.of();
        byte[] status = new byte[0];
        int sweepIndex;
        boolean verifyReady;
        int correct, wrong, extra;
        final Set<Long> wrongKeys = new HashSet<>();
        final Set<Long> extraKeys = new HashSet<>();
        Instance(Path file, BuildMateSchematicReader.Blueprint bp, Player player) {
            this.file = file; this.blueprint = bp;
            double yaw = Math.toRadians(player.getYRot());
            this.x = player.getBlockX() + (int) Math.round(-Math.sin(yaw) * 4.0);
            this.y = player.getBlockY();
            this.z = player.getBlockZ() + (int) Math.round(Math.cos(yaw) * 4.0);
        }
    }
    public static void handleWorldChange(Object currentWorld) {
        if (worldIdentity == currentWorld) return;
        ACTIVE.clear(); focused = null; worldIdentity = currentWorld;
        BuildMateBlockModels.clear(); invalidate();
    }
    public static void activate(Path file, Player player) throws IOException { activate(file, player, null); }
    public static void activate(Path file, Player player, BuildMateSchematicReader.Blueprint prepared) throws IOException {
        Path key = file.toAbsolutePath().normalize();
        Instance existing = ACTIVE.get(key);
        if (existing == null) {
            BuildMateSchematicReader.Blueprint bp = prepared != null ? prepared : BuildMateSchematicReader.readBlueprint(file);
            existing = new Instance(key, bp, player);
            ACTIVE.put(key, existing);
        }
        focused = key; invalidate();
    }
    public static void deactivate(Path file) {
        if (file == null) return;
        Path key = file.toAbsolutePath().normalize();
        ACTIVE.remove(key);
        if (key.equals(focused)) focused = ACTIVE.isEmpty() ? null : ACTIVE.keySet().stream().reduce((a, b) -> b).orElse(null);
        invalidate();
    }
    public static boolean isActive(Path file) { return file != null && ACTIVE.containsKey(file.toAbsolutePath().normalize()); }
    public static void focus(Path file) {
        if (file == null) return;
        Path key = file.toAbsolutePath().normalize();
        if (ACTIVE.containsKey(key)) focused = key;
    }
    public static int activeCount() { return ACTIVE.size(); }
    public static boolean hasFocused() { return focused() != null; }
    public static float focusedOpacity() { Instance i = focused(); return i == null ? 0.45f : i.opacity; }
    public static int focusedLayer() { Instance i = focused(); return i == null ? -1 : i.layer; }
    public static int focusedHeight() { Instance i = focused(); return i == null ? 0 : i.blueprint.summary().height(); }
    public static String focusedPlacementStatus() { Instance i = focused(); return i == null ? "Нет выбранной голограммы" : status(i.file); }
    public static String status(Path file) {
        if (file == null) return "Не выбрана";
        Instance i = ACTIVE.get(file.toAbsolutePath().normalize());
        if (i == null) return "Не отображается";
        String layerText = i.layer < 0 ? "все слои" : "слой " + (i.layer + 1) + "/" + i.blueprint.summary().height();
        return (i.visible ? "показана" : "скрыта") + (i.locked ? ", закреплена" : ", свободна")
                + ", " + layerText + ", поворот " + (i.rotation * 90) + "°, прозрачность "
                + Math.round((1.0f - i.opacity) * 100) + "%";
    }
    public static void toggleFocusedVisibility() { Instance i = focused(); if (i == null) return; i.visible = !i.visible; invalidate(); }
    public static boolean isFocusedLocked() { Instance i = focused(); return i != null && i.locked; }
    public static void toggleFocusedLock() { Instance i = focused(); if (i == null) return; i.locked = !i.locked; invalidate(); }
    public static void rotateFocused(int dir) { Instance i = focused(); if (i == null || i.locked) return; i.rotation = Math.floorMod(i.rotation + dir, 4); i.transformDirty = true; invalidateVerification(); invalidate(); }
    public static void moveFocused(int dx, int dy, int dz) { Instance i = focused(); if (i == null || i.locked) return; i.x += dx; i.y += dy; i.z += dz; i.transformDirty = true; invalidateVerification(); invalidate(); }
    public static void moveFocusedRelative(Player player, int strafe, int forward) {
        Instance i = focused(); if (i == null || i.locked || player == null) return;
        double yaw = Math.toRadians(player.getYRot());
        i.x += (int) Math.round(-strafe * Math.cos(yaw) - forward * Math.sin(yaw));
        i.z += (int) Math.round(-strafe * Math.sin(yaw) + forward * Math.cos(yaw));
        i.transformDirty = true; invalidateVerification(); invalidate();
    }
    public static void changeLayerFocused(int dir) {
        Instance i = focused(); if (i == null) return;
        int h = Math.max(1, i.blueprint.summary().height());
        if (dir > 0) { if (i.layer < 0) i.layer = 0; else if (i.layer >= h - 1) i.layer = -1; else i.layer++; }
        else { if (i.layer < 0) i.layer = h - 1; else if (i.layer <= 0) i.layer = -1; else i.layer--; }
        invalidate();
    }
    public static void adjustOpacityFocused(float delta) { Instance i = focused(); if (i == null) return; i.opacity = Math.max(0.06f, Math.min(0.85f, i.opacity + delta)); invalidate(); }
    public static void resetFocusedPosition(Player player) {
        Instance i = focused(); if (i == null || i.locked || player == null) return;
        double yaw = Math.toRadians(player.getYRot());
        i.x = player.getBlockX() + (int) Math.round(-Math.sin(yaw) * 4.0);
        i.y = player.getBlockY();
        i.z = player.getBlockZ() + (int) Math.round(Math.cos(yaw) * 4.0);
        i.rotation = 0; i.layer = -1; i.transformDirty = true; invalidateVerification(); invalidate();
    }
    public static String focusedFileName() { Instance i = focused(); return i == null ? "" : i.file.getFileName().toString(); }
    private static Instance focused() { return focused == null ? null : ACTIVE.get(focused); }
    public static void invalidate() { dirty = true; }
    public static void invalidateVerification() {
        for (Instance i : ACTIVE.values()) {
            i.verifyReady = false; i.sweepIndex = 0; i.correct = 0; i.wrong = 0; i.extra = 0;
            i.wrongKeys.clear(); i.extraKeys.clear(); i.status = new byte[0];
        }
        invalidate();
    }
    private static void ensureTransformed(Instance i) {
        if (!i.transformDirty) return;
        BuildMateSchematicReader.Summary s = i.blueprint.summary();
        List<Transformed> list = new ArrayList<>(i.blueprint.blocks().size());
        Map<Long, String> expected = new HashMap<>();
        int minX = Integer.MAX_VALUE, minY = Integer.MAX_VALUE, minZ = Integer.MAX_VALUE;
        int maxX = Integer.MIN_VALUE, maxY = Integer.MIN_VALUE, maxZ = Integer.MIN_VALUE;
        for (BuildMateSchematicReader.Block b : i.blueprint.blocks()) {
            int rx, rz;
            switch (i.rotation) {
                case 1 -> { rx = s.length() - 1 - b.z(); rz = b.x(); }
                case 2 -> { rx = s.width() - 1 - b.x(); rz = s.length() - 1 - b.z(); }
                case 3 -> { rx = b.z(); rz = s.width() - 1 - b.x(); }
                default -> { rx = b.x(); rz = b.z(); }
            }
            int wx = i.x + rx, wy = i.y + b.y(), wz = i.z + rz;
            list.add(new Transformed(wx, wy, wz, b.id(), b.state()));
            expected.put(positionKey(wx, wy, wz), b.id());
            minX = Math.min(minX, wx); minY = Math.min(minY, wy); minZ = Math.min(minZ, wz);
            maxX = Math.max(maxX, wx); maxY = Math.max(maxY, wy); maxZ = Math.max(maxZ, wz);
        }
        i.transformed = list; i.expected = expected;
        if (list.isEmpty()) { i.minX = i.minY = i.minZ = 0; i.sizeX = i.sizeY = i.sizeZ = 0; }
        else { i.minX = minX; i.minY = minY; i.minZ = minZ; i.sizeX = maxX - minX + 1; i.sizeY = maxY - minY + 1; i.sizeZ = maxZ - minZ + 1; }
        i.transformDirty = false; i.verifyReady = false;
    }
    public static List<Voxel> snapshot() {
        if (!dirty) return cachedSnapshot;
        List<Voxel> result = new ArrayList<>();
        List<Overlay> overlays = new ArrayList<>();
        boolean verification = BuildMateConfig.verificationEnabled();
        boolean onlyAvailable = BuildMateConfig.onlyAvailable();
        for (Instance i : ACTIVE.values()) {
            if (!i.visible) continue;
            ensureTransformed(i);
            int minLayer = i.layer < 0 ? 0 : i.layer;
            int maxLayer = i.layer < 0 ? i.blueprint.summary().height() - 1 : i.layer;
            Map<String, Long> used = onlyAvailable ? new HashMap<>() : Map.of();
            for (Transformed t : i.transformed) {
                int localY = t.y() - i.y;
                if (localY < minLayer || localY > maxLayer) continue;
                if (verification && i.verifyReady) {
                    int idx = indexOf(i, t.x(), t.y(), t.z());
                    if (idx >= 0 && idx < i.status.length) { byte st = i.status[idx]; if (st == 1 || st == 3) continue; }
                }
                if (onlyAvailable) {
                    long have = availability.getOrDefault(t.id(), 0L);
                    long spent = used.getOrDefault(t.id(), 0L);
                    if (have - spent <= 0) continue;
                    used.merge(t.id(), 1L, Long::sum);
                }
                result.add(new Voxel(t.x(), t.y(), t.z(), t.state(), i.opacity));
            }
            if (verification && i.verifyReady) {
                for (long key : i.wrongKeys) { int[] xyz = decodeKey(key); int ly = xyz[1] - i.y; if (ly < minLayer || ly > maxLayer) continue; overlays.add(new Overlay(xyz[0], xyz[1], xyz[2], 0)); }
                for (long key : i.extraKeys) { int[] xyz = decodeKey(key); int ly = xyz[1] - i.y; if (ly < minLayer || ly > maxLayer) continue; overlays.add(new Overlay(xyz[0], xyz[1], xyz[2], 1)); }
            }
        }
        cachedSnapshot = List.copyOf(result);
        cachedOverlays = List.copyOf(overlays);
        dirty = false;
        return cachedSnapshot;
    }
    public static List<Overlay> overlaySnapshot() { snapshot(); return cachedOverlays; }
    public static Progress focusedProgress() {
        Instance i = focused();
        if (i == null) return new Progress(0, 0, 0, 0);
        ensureTransformed(i);
        return new Progress(i.correct, i.expected.size(), i.wrong, i.extra);
    }
    public static void tick(Level level, Player player) {
        if (level == null) return;
        if (BuildMateConfig.onlyAvailable() && player != null) {
            availabilityTicker++;
            if (availabilityTicker >= 20 || availability.isEmpty()) {
                availabilityTicker = 0;
                BuildMateInventoryScanner.Snapshot snap = BuildMateInventoryScanner.scan(player);
                Map<String, Long> merged = new TreeMap<>(snap.directItems());
                snap.shulkerItems().forEach((id, c) -> merged.merge(id, c, Long::sum));
                availability = Map.copyOf(merged);
                invalidate();
            }
        }
        if (!BuildMateConfig.verificationEnabled()) return;
        int budget = SWEEP_BUDGET_PER_TICK;
        boolean changed = false;
        for (Instance i : ACTIVE.values()) {
            if (!i.visible) continue;
            ensureTransformed(i);
            long volume = (long) i.sizeX * i.sizeY * i.sizeZ;
            if (volume <= 0 || volume > MAX_VERIFY_VOLUME) continue;
            if (!i.verifyReady) {
                i.status = new byte[(int) volume]; i.sweepIndex = 0; i.correct = 0; i.wrong = 0; i.extra = 0;
                i.wrongKeys.clear(); i.extraKeys.clear(); i.verifyReady = true;
            }
            int total = i.status.length;
            int n = Math.min(budget, total - i.sweepIndex);
            for (int k = 0; k < n; k++) { changed |= classify(i, i.sweepIndex, level); i.sweepIndex++; }
            budget -= n;
            if (i.sweepIndex >= total) i.sweepIndex = 0;
            if (budget <= 0) break;
        }
        if (changed) invalidate();
    }
    public static void recheckAround(Level level, BlockPos center) {
        if (level == null || center == null || !BuildMateConfig.verificationEnabled()) return;
        boolean changed = false;
        for (Instance i : ACTIVE.values()) {
            if (!i.visible || !i.verifyReady) continue;
            for (int dx = -2; dx <= 2; dx++) for (int dy = -2; dy <= 2; dy++) for (int dz = -2; dz <= 2; dz++) {
                int idx = indexOf(i, center.getX() + dx, center.getY() + dy, center.getZ() + dz);
                if (idx >= 0 && idx < i.status.length) changed |= classify(i, idx, level);
            }
        }
        if (changed) invalidate();
    }
    private static boolean classify(Instance i, int idx, Level level) {
        int x = i.minX + idx % i.sizeX;
        int rem = idx / i.sizeX;
        int z = i.minZ + rem % i.sizeZ;
        int y = i.minY + rem / i.sizeZ;
        long key = positionKey(x, y, z);
        String expected = i.expected.get(key);
        BlockState world = level.getBlockState(new BlockPos(x, y, z));
        boolean air = world.isAir();
        byte next;
        if (expected == null) next = air ? (byte) 0 : (byte) 4;
        else if (air) next = (byte) 2;
        else next = BuiltInRegistries.BLOCK.getKey(world.getBlock()).toString().equals(expected) ? (byte) 1 : (byte) 3;
        byte prev = i.status[idx];
        if (prev == next) return false;
        i.status[idx] = next;
        if (prev == 1) i.correct--;
        else if (prev == 3) { i.wrong--; i.wrongKeys.remove(key); }
        else if (prev == 4) { i.extra--; i.extraKeys.remove(key); }
        if (next == 1) i.correct++;
        else if (next == 3) { i.wrong++; i.wrongKeys.add(key); }
        else if (next == 4) { i.extra++; i.extraKeys.add(key); }
        return true;
    }
    private static int indexOf(Instance i, int x, int y, int z) {
        int dx = x - i.minX, dy = y - i.minY, dz = z - i.minZ;
        if (dx < 0 || dy < 0 || dz < 0 || dx >= i.sizeX || dy >= i.sizeY || dz >= i.sizeZ) return -1;
        return (dy * i.sizeZ + dz) * i.sizeX + dx;
    }
    private static long positionKey(int x, int y, int z) {
        return (((long) x & 0x3FFFFFFL) << 38) | (((long) z & 0x3FFFFFFL) << 12) | ((long) y & 0xFFFL);
    }
    private static int[] decodeKey(long key) {
        int x = (int) (key >> 38);
        int z = (int) ((key >> 12) & 0x3FFFFFFL);
        int y = (int) (key & 0xFFFL);
        if ((x & 0x2000000) != 0) x |= 0xFC000000;
        if ((z & 0x2000000) != 0) z |= 0xFC000000;
        if ((y & 0x800) != 0) y |= 0xFFFFF000;
        return new int[]{x, y, z};
    }
}
'''
print("part A written")
for name, src in F.items():
    open(os.path.join(OUT, name), "w", encoding="utf-8").write(src.lstrip("\n"))
# ==================== ЧАСТЬ 2: остальные 8 файлов + версия ====================
F = {}
F["BuildMateSchematicReader.java"] = r'''
package ru.buildmate.client;
import java.io.BufferedInputStream;
import java.io.DataInputStream;
import java.io.IOException;
import java.io.InputStream;
import java.nio.file.Files;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.Comparator;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Locale;
import java.util.Map;
import java.util.TreeMap;
import java.util.zip.GZIPInputStream;
public final class BuildMateSchematicReader {
    private static final long MAX_BLOCKS = 10_000_000L;
    private static final int MAX_NBT_DEPTH = 64;
    private static final int MAX_ARRAY_LENGTH = 32_000_000;
    private static final int MAX_PREVIEW_BLOCKS = 250_000;
    public static final String UNKNOWN_BLOCK_ID = "buildmate:unknown_block";
    private BuildMateSchematicReader() { }
    public record Summary(String name, int width, int height, int length,
                          long blockCount, int unknownBlockCount, Map<String, Long> materials) {
        public List<Map.Entry<String, Long>> mostUsed(int limit) {
            return materials.entrySet().stream()
                    .sorted(Map.Entry.<String, Long>comparingByValue(Comparator.reverseOrder())
                            .thenComparing(Map.Entry.comparingByKey()))
                    .limit(limit).toList();
        }
    }
    public record Block(int x, int y, int z, String id, String state) { }
    public record Blueprint(Summary summary, List<Block> blocks) { }
    private record RawBlock(long x, long y, long z, String id, String state) { }
    public static Summary read(Path file) throws IOException { return readBlueprint(file).summary(); }
    public static Blueprint readBlueprint(Path file) throws IOException {
        Map<String, Object> root = readNbt(file);
        String name = file.getFileName().toString();
        String lower = name.toLowerCase(Locale.ROOT);
        if (lower.endsWith(".litematic")) return readLitematicBlueprint(name, root);
        if (lower.endsWith(".schem")) return readSpongeBlueprint(name, root);
        throw new IOException("Сейчас поддерживаются .litematic и современные .schem. Формат .schematic пока не разбирается.");
    }
    private static Blueprint readLitematicBlueprint(String name, Map<String, Object> root) throws IOException {
        Map<String, Object> regions = asMap(root.get("Regions"));
        if (regions.isEmpty()) throw new IOException("В файле не найдены области Regions.");
        List<RawBlock> rawBlocks = new ArrayList<>();
        int unknownBlocks = 0;
        long minX = Long.MAX_VALUE, minY = Long.MAX_VALUE, minZ = Long.MAX_VALUE;
        long maxX = Long.MIN_VALUE, maxY = Long.MIN_VALUE, maxZ = Long.MIN_VALUE;
        long volumeTotal = 0;
        for (Map.Entry<String, Object> regionEntry : regions.entrySet()) {
            Map<String, Object> region = asMap(regionEntry.getValue());
            Map<String, Object> size = asMap(region.get("Size"));
            int signedX = asInt(size.get("x"));
            int signedY = asInt(size.get("y"));
            int signedZ = asInt(size.get("z"));
            int sx = Math.abs(signedX), sy = Math.abs(signedY), sz = Math.abs(signedZ);
            long volume = (long) sx * sy * sz;
            volumeTotal += volume;
            if (sx == 0 || sy == 0 || sz == 0 || volume > MAX_BLOCKS || volumeTotal > MAX_BLOCKS) {
                throw new IOException("Схема слишком большая или содержит некорректный регион: " + regionEntry.getKey());
            }
            List<?> palette = asList(region.get("BlockStatePalette"));
            long[] packed = asLongArray(region.get("BlockStates"));
            if (palette.isEmpty() || packed.length == 0) throw new IOException("В регионе нет палитры блоков или массива BlockStates.");
            int bits = Math.max(2, 64 - Long.numberOfLeadingZeros(palette.size() - 1L));
            long expectedLongs = ((volume * bits) + 63L) / 64L;
            if (packed.length < expectedLongs) throw new IOException("Массив BlockStates короче ожидаемого размера.");
            long mask = (1L << bits) - 1L;
            String[] names = new String[palette.size()];
            String[] states = new String[palette.size()];
            for (int i = 0; i < palette.size(); i++) {
                Map<String, Object> state = asMap(palette.get(i));
                String blockName = asString(state.get("Name"));
                if (blockName == null || blockName.isBlank()) blockName = "minecraft:unknown";
                blockName = blockName.trim();
                states[i] = blockName;
                names[i] = baseBlockName(blockName);
            }
            Map<String, Object> position = asMap(region.get("Position"));
            long px = asLong(position.get("x"));
            long py = asLong(position.get("y"));
            long pz = asLong(position.get("z"));
            long regionMinX = px + (signedX < 0 ? signedX + 1L : 0L);
            long regionMinY = py + (signedY < 0 ? signedY + 1L : 0L);
            long regionMinZ = pz + (signedZ < 0 ? signedZ + 1L : 0L);
            minX = Math.min(minX, regionMinX); minY = Math.min(minY, regionMinY); minZ = Math.min(minZ, regionMinZ);
            maxX = Math.max(maxX, regionMinX + sx - 1L);
            maxY = Math.max(maxY, regionMinY + sy - 1L);
            maxZ = Math.max(maxZ, regionMinZ + sz - 1L);
            for (long index = 0; index < volume; index++) {
                long startBit = index * bits;
                int startLong = (int) (startBit >>> 6);
                int endLong = (int) (((index + 1L) * bits - 1L) >>> 6);
                int bitOffset = (int) (startBit & 63L);
                long value;
                if (startLong == endLong) value = (packed[startLong] >>> bitOffset) & mask;
                else value = ((packed[startLong] >>> bitOffset) | (packed[endLong] << (64 - bitOffset))) & mask;
                int paletteIndex = (int) value;
                String blockName;
                String blockState;
                if (paletteIndex < 0 || paletteIndex >= names.length) {
                    blockName = UNKNOWN_BLOCK_ID; blockState = UNKNOWN_BLOCK_ID; unknownBlocks++;
                } else { blockName = names[paletteIndex]; blockState = states[paletteIndex]; }
                if (isAir(blockName)) continue;
                if (rawBlocks.size() >= MAX_PREVIEW_BLOCKS) throw new IOException("Предпросмотр ограничен 250 000 блоками. Раздели очень большую схему на части.");
                int localX = (int) (index % sx);
                int localZ = (int) ((index / sx) % sz);
                int localY = (int) (index / ((long) sx * sz));
                long worldX = px + (signedX < 0 ? -localX : localX);
                long worldY = py + (signedY < 0 ? -localY : localY);
                long worldZ = pz + (signedZ < 0 ? -localZ : localZ);
                rawBlocks.add(new RawBlock(worldX, worldY, worldZ, blockName, blockState));
            }
        }
        if (minX == Long.MAX_VALUE) return new Blueprint(new Summary(name, 0, 0, 0, 0, unknownBlocks, Map.of()), List.of());
        List<Block> blocks = new ArrayList<>(rawBlocks.size());
        Map<String, Long> materials = new TreeMap<>();
        for (RawBlock block : rawBlocks) {
            blocks.add(new Block(Math.toIntExact(block.x() - minX), Math.toIntExact(block.y() - minY),
                    Math.toIntExact(block.z() - minZ), block.id(), block.state()));
            if (!UNKNOWN_BLOCK_ID.equals(block.id())) materials.merge(block.id(), 1L, Long::sum);
        }
        Summary summary = new Summary(name, safeDimension(maxX - minX + 1), safeDimension(maxY - minY + 1),
                safeDimension(maxZ - minZ + 1), blocks.size(), unknownBlocks, Map.copyOf(materials));
        return new Blueprint(summary, List.copyOf(blocks));
    }
    private static Blueprint readSpongeBlueprint(String name, Map<String, Object> root) throws IOException {
        Map<String, Object> schematic = asMap(root.get("Schematic"));
        if (schematic.isEmpty()) schematic = root;
        int width = asInt(schematic.get("Width"));
        int height = asInt(schematic.get("Height"));
        int length = asInt(schematic.get("Length"));
        long volume = (long) width * height * length;
        if (width <= 0 || height <= 0 || length <= 0 || volume <= 0 || volume > MAX_BLOCKS) throw new IOException("Некорректные размеры или слишком большая схема.");
        Map<String, Object> blocksTag = asMap(schematic.get("Blocks"));
        if (blocksTag.isEmpty()) blocksTag = schematic;
        Map<String, Object> palette = asMap(blocksTag.get("Palette"));
        if (palette.isEmpty()) palette = asMap(blocksTag.get("BlockPalette"));
        if (palette.isEmpty()) palette = asMap(schematic.get("Palette"));
        if (palette.isEmpty()) palette = asMap(schematic.get("BlockPalette"));
        Object dataObject = blocksTag.get("Data");
        if (dataObject == null) dataObject = blocksTag.get("BlockData");
        if (dataObject == null) dataObject = schematic.get("BlockData");
        byte[] data = asByteArray(dataObject);
        if (palette.isEmpty() || data.length == 0) throw new IOException("Не найдены палитра и данные блоков. Возможно, это старый формат .schematic.");
        int maxIndex = -1;
        Map<String, Integer> paletteIndexes = new LinkedHashMap<>();
        for (Map.Entry<String, Object> entry : palette.entrySet()) {
            int index = asInt(entry.getValue());
            if (index < 0 || index > 1_000_000) throw new IOException("Некорректный индекс палитры.");
            paletteIndexes.put(entry.getKey(), index);
            maxIndex = Math.max(maxIndex, index);
        }
        String[] names = new String[maxIndex + 1];
        String[] states = new String[maxIndex + 1];
        for (Map.Entry<String, Integer> entry : paletteIndexes.entrySet()) {
            names[entry.getValue()] = baseBlockName(entry.getKey());
            states[entry.getValue()] = entry.getKey();
        }
        List<Block> result = new ArrayList<>();
        Map<String, Long> materials = new TreeMap<>();
        int offset = 0;
        for (long index = 0; index < volume; index++) {
            int value = 0;
            int shift = 0;
            boolean complete = false;
            while (offset < data.length && shift < 35) {
                int current = data[offset++] & 0xFF;
                value |= (current & 0x7F) << shift;
                if ((current & 0x80) == 0) { complete = true; break; }
                shift += 7;
            }
            if (!complete) throw new IOException("Данные блоков схемы оборваны или повреждены.");
            if (value >= names.length || names[value] == null) throw new IOException("В данных схемы найден неизвестный блок.");
            String id = names[value];
            if (isAir(id)) continue;
            if (result.size() >= MAX_PREVIEW_BLOCKS) throw new IOException("Предпросмотр ограничен 250 000 блоками. Раздели очень большую схему на части.");
            int x = (int) (index % width);
            int z = (int) ((index / width) % length);
            int y = (int) (index / ((long) width * length));
            result.add(new Block(x, y, z, id, states[value]));
            materials.merge(id, 1L, Long::sum);
        }
        Summary summary = new Summary(name, width, height, length, result.size(), 0, Map.copyOf(materials));
        return new Blueprint(summary, List.copyOf(result));
    }
    private static String baseBlockName(String value) {
        int bracket = value.indexOf('[');
        return (bracket >= 0 ? value.substring(0, bracket) : value).trim();
    }
    private static boolean isAir(String blockName) {
        return blockName.equals("minecraft:air") || blockName.equals("minecraft:cave_air") || blockName.equals("minecraft:void_air");
    }
    private static Map<String, Object> readNbt(Path file) throws IOException {
        try (InputStream raw = new BufferedInputStream(Files.newInputStream(file))) {
            raw.mark(2);
            int first = raw.read();
            int second = raw.read();
            raw.reset();
            InputStream decoded = first == 0x1F && second == 0x8B ? new GZIPInputStream(raw) : raw;
            try (DataInputStream input = new DataInputStream(decoded)) {
                int type = input.readUnsignedByte();
                if (type != 10) throw new IOException("Корневой тег файла не является NBT-компаундом.");
                input.readUTF();
                return asMap(readPayload(input, type, 0));
            }
        } catch (ArithmeticException exception) {
            throw new IOException("Размеры схемы слишком велики.", exception);
        }
    }
    private static Object readPayload(DataInputStream input, int type, int depth) throws IOException {
        if (depth > MAX_NBT_DEPTH) throw new IOException("Слишком глубокая структура NBT.");
        return switch (type) {
            case 1 -> input.readByte();
            case 2 -> input.readShort();
            case 3 -> input.readInt();
            case 4 -> input.readLong();
            case 5 -> input.readFloat();
            case 6 -> input.readDouble();
            case 7 -> {
                int length = checkedLength(input.readInt());
                byte[] values = new byte[length];
                input.readFully(values);
                yield values;
            }
            case 8 -> input.readUTF();
            case 9 -> {
                int childType = input.readUnsignedByte();
                int length = checkedLength(input.readInt());
                List<Object> values = new ArrayList<>(Math.min(length, 1_000_000));
                for (int i = 0; i < length; i++) values.add(readPayload(input, childType, depth + 1));
                yield values;
            }
            case 10 -> {
                Map<String, Object> values = new LinkedHashMap<>();
                while (true) {
                    int childType = input.readUnsignedByte();
                    if (childType == 0) break;
                    String key = input.readUTF();
                    values.put(key, readPayload(input, childType, depth + 1));
                }
                yield values;
            }
            case 11 -> {
                int length = checkedLength(input.readInt());
                int[] values = new int[length];
                for (int i = 0; i < length; i++) values[i] = input.readInt();
                yield values;
            }
            case 12 -> {
                int length = checkedLength(input.readInt());
                long[] values = new long[length];
                for (int i = 0; i < length; i++) values[i] = input.readLong();
                yield values;
            }
            default -> throw new IOException("Неизвестный тип NBT: " + type);
        };
    }
    private static int checkedLength(int length) throws IOException {
        if (length < 0 || length > MAX_ARRAY_LENGTH) throw new IOException("Слишком большой массив в NBT.");
        return length;
    }
    @SuppressWarnings("unchecked")
    private static Map<String, Object> asMap(Object value) {
        return value instanceof Map<?, ?> map ? (Map<String, Object>) map : Map.of();
    }
    private static List<?> asList(Object value) { return value instanceof List<?> list ? list : List.of(); }
    private static long[] asLongArray(Object value) { return value instanceof long[] array ? array : new long[0]; }
    private static byte[] asByteArray(Object value) { return value instanceof byte[] array ? array : new byte[0]; }
    private static String asString(Object value) { return value instanceof String string ? string : null; }
    private static int asInt(Object value) { return value instanceof Number number ? number.intValue() : 0; }
    private static long asLong(Object value) { return value instanceof Number number ? number.longValue() : 0L; }
    private static int safeDimension(long value) throws IOException {
        if (value <= 0 || value > Integer.MAX_VALUE) throw new IOException("Некорректные границы регионов.");
        return (int) value;
    }
}
'''
F["BuildMateWorldRenderer.java"] = r'''
package ru.buildmate.client;
import java.util.ArrayList;
import java.util.HashSet;
import java.util.LinkedHashSet;
import java.util.List;
import java.util.Optional;
import java.util.Set;
import com.mojang.blaze3d.pipeline.RenderPipeline;
import com.mojang.blaze3d.systems.RenderSystem;
import com.mojang.blaze3d.vertex.DefaultVertexFormat;
import com.mojang.blaze3d.vertex.VertexConsumer;
import com.mojang.blaze3d.vertex.VertexFormat;
import com.mojang.renderpearl.api.buffers.GpuBufferSlice;
import com.mojang.renderpearl.api.commands.RenderPass;
import com.mojang.renderpearl.api.pipeline.BlendFunction;
import com.mojang.renderpearl.api.pipeline.ColorTargetState;
import com.mojang.renderpearl.api.pipeline.PrimitiveTopology;
import org.joml.Matrix4f;
import org.joml.Matrix4fc;
import org.joml.Vector3f;
import org.joml.Vector4f;
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientLifecycleEvents;
import net.fabricmc.fabric.api.client.rendering.v1.level.LevelExtractionEvents;
import net.fabricmc.fabric.api.client.rendering.v1.level.LevelRenderEvents;
import net.fabricmc.fabric.api.client.rendering.v1.level.LevelTerrainRenderContext;
import net.fabricmc.fabric.api.client.rendering.v1.level.LevelTranslucentRenderContext;
import net.minecraft.client.Minecraft;
import net.minecraft.client.renderer.BindGroupLayouts;
import net.minecraft.client.renderer.StagedVertexBuffer;
import net.minecraft.client.renderer.pipeline.RenderPipelines;
import net.minecraft.client.renderer.rendertype.RenderType;
import net.minecraft.client.renderer.texture.TextureAtlas;
import net.minecraft.client.renderer.texture.TextureResources;
import net.minecraft.resources.Identifier;
import net.minecraft.world.phys.Vec3;
public final class BuildMateWorldRenderer {
    private static final int MAX_RENDER_BLOCKS_PER_FRAME = 60_000;
    private static final int MAX_OVERLAYS_PER_FRAME = 20_000;
    private static final double MAX_RENDER_DISTANCE_SQUARED = 192.0 * 192.0;
    private static final float BLUE_R = 0.45f;
    private static final float BLUE_G = 0.72f;
    private static final float BLUE_B = 0.95f;
    private static final RenderPipeline TEX_PIPELINE = RenderPipeline.builder(RenderPipelines.GLOBALS_SNIPPET)
            .withLocation(Identifier.fromNamespaceAndPath(BuildMateClient.MOD_ID, "pipeline/hologram_textured"))
            .withBindGroupLayout(BindGroupLayouts.PROJECTION)
            .withBindGroupLayout(BindGroupLayouts.DYNAMIC_TRANSFORMS)
            .withBindGroupLayout(BindGroupLayouts.SAMPLER0)
            .withFragmentShader("core/position_tex_color")
            .withCull(false)
            .withVertexShader("core/position_tex_color")
            .withVertexBinding(0, DefaultVertexFormat.POSITION_TEX_COLOR)
            .withPrimitiveTopology(PrimitiveTopology.QUADS)
            .withColorTargetState(new ColorTargetState(BlendFunction.TRANSLUCENT))
            .withDepthStencilState(Optional.empty())
            .build();
    private static final RenderPipeline COLOR_PIPELINE = RenderPipeline.builder(RenderPipelines.GLOBALS_SNIPPET)
            .withLocation(Identifier.fromNamespaceAndPath(BuildMateClient.MOD_ID, "pipeline/hologram"))
            .withBindGroupLayout(BindGroupLayouts.PROJECTION)
            .withBindGroupLayout(BindGroupLayouts.DYNAMIC_TRANSFORMS)
            .withFragmentShader("core/position_color")
            .withCull(false)
            .withVertexShader("core/position_color")
            .withVertexBinding(0, DefaultVertexFormat.POSITION_COLOR)
            .withPrimitiveTopology(PrimitiveTopology.QUADS)
            .withColorTargetState(new ColorTargetState(BlendFunction.TRANSLUCENT))
            .withDepthStencilState(Optional.empty())
            .build();
    private static final Vector4f COLOR_MODULATOR = new Vector4f(1f, 1f, 1f, 1f);
    private static final Vector3f MODEL_OFFSET = new Vector3f();
    private static final Matrix4f TEXTURE_MATRIX = new Matrix4f();
    private static final StagedVertexBuffer TEX_BUFFER =
            new StagedVertexBuffer(() -> "BuildMate Hologram Textured Buffer", RenderType.SMALL_BUFFER_SIZE * 16);
    private static final StagedVertexBuffer COLOR_BUFFER =
            new StagedVertexBuffer(() -> "BuildMate Hologram Color Buffer", RenderType.SMALL_BUFFER_SIZE * 4);
    private static List<BuildMateHologram.Voxel> extracted = List.of();
    private static List<BuildMateHologram.Overlay> extractedOverlays = List.of();
    private static List<BuildMateHologram.Voxel> occupancySource = List.of();
    private static Set<Long> occupiedAll = Set.of();
    private static StagedVertexBuffer.Draw texDraw;
    private static StagedVertexBuffer.Draw colorDraw;
    private static boolean registered;
    private static Identifier blockAtlasId;
    private static boolean atlasLookupFailed;
    private BuildMateWorldRenderer() { }
    public static void register() {
        if (registered) return;
        registered = true;
        LevelExtractionEvents.END_EXTRACTION.register(context -> {
            extracted = BuildMateHologram.snapshot();
            extractedOverlays = BuildMateHologram.overlaySnapshot();
            Set<String> states = new LinkedHashSet<>();
            for (BuildMateHologram.Voxel voxel : extracted) states.add(voxel.state());
            BuildMateBlockModels.warm(states);
        });
        LevelRenderEvents.BEFORE_RENDER_PASS.register(BuildMateWorldRenderer::prepare);
        LevelRenderEvents.AFTER_TRANSLUCENT_TERRAIN.register(BuildMateWorldRenderer::draw);
        LevelRenderEvents.AFTER_RENDER_PASS.register(ignored -> {
            TEX_BUFFER.endFrame();
            COLOR_BUFFER.endFrame();
        });
        ClientLifecycleEvents.CLIENT_STOPPING.register(client -> {
            TEX_BUFFER.close();
            COLOR_BUFFER.close();
        });
    }
    private static void prepare(LevelTerrainRenderContext context) {
        texDraw = null;
        colorDraw = null;
        List<BuildMateHologram.Voxel> source = extracted;
        if (source.isEmpty() && extractedOverlays.isEmpty()) return;
        if (source != occupancySource) {
            Set<Long> nextOccupied = new HashSet<>(Math.max(16, source.size() * 2));
            for (BuildMateHologram.Voxel voxel : source) nextOccupied.add(positionKey(voxel.x(), voxel.y(), voxel.z()));
            occupiedAll = nextOccupied;
            occupancySource = source;
        }
        Vec3 camera = context.levelState().cameraRenderState.pos;
        Matrix4f cameraMatrix = new Matrix4f();
        cameraMatrix.translate((float) -camera.x, (float) -camera.y, (float) -camera.z);
        List<BuildMateHologram.Voxel> visible = new ArrayList<>(Math.min(source.size(), MAX_RENDER_BLOCKS_PER_FRAME));
        for (BuildMateHologram.Voxel voxel : source) {
            double dx = voxel.x() + 0.5 - camera.x;
            double dy = voxel.y() + 0.5 - camera.y;
            double dz = voxel.z() + 0.5 - camera.z;
            if (dx * dx + dy * dy + dz * dz > MAX_RENDER_DISTANCE_SQUARED) continue;
            visible.add(voxel);
            if (visible.size() >= MAX_RENDER_BLOCKS_PER_FRAME) break;
        }
        boolean hasTex = false;
        boolean hasColor = false;
        VertexConsumer texOut = null;
        VertexConsumer colorOut = null;
        boolean useTex = blockAtlas() != null;
        for (BuildMateHologram.Voxel voxel : visible) {
            List<BuildMateBlockModels.Quad> quads = BuildMateBlockModels.quads(voxel.state());
            if (useTex && !quads.isEmpty()) {
                if (texOut == null) {
                    texDraw = appendDraw(TEX_BUFFER, TEX_PIPELINE);
                    texOut = TEX_BUFFER.getVertexBuilder(texDraw);
                }
                emitModel(texOut, cameraMatrix, voxel, quads);
                hasTex = true;
            } else {
                if (colorOut == null) {
                    colorDraw = appendDraw(COLOR_BUFFER, COLOR_PIPELINE);
                    colorOut = COLOR_BUFFER.getVertexBuilder(colorDraw);
                }
                emitCube(colorOut, cameraMatrix, voxel.x(), voxel.y(), voxel.z(),
                        BLUE_R, BLUE_G, BLUE_B, voxel.alpha(), occupiedAll, true);
                hasColor = true;
            }
        }
        int overlayCount = 0;
        for (BuildMateHologram.Overlay overlay : extractedOverlays) {
            double dx = overlay.x() + 0.5 - camera.x;
            double dy = overlay.y() + 0.5 - camera.y;
            double dz = overlay.z() + 0.5 - camera.z;
            if (dx * dx + dy * dy + dz * dz > MAX_RENDER_DISTANCE_SQUARED) continue;
            if (colorOut == null) {
                colorDraw = appendDraw(COLOR_BUFFER, COLOR_PIPELINE);
                colorOut = COLOR_BUFFER.getVertexBuilder(colorDraw);
            }
            if (overlay.kind() == 0) {
                emitCube(colorOut, cameraMatrix, overlay.x(), overlay.y(), overlay.z(),
                        0.92f, 0.30f, 0.26f, 0.5f, Set.of(), false);
            } else {
                emitCube(colorOut, cameraMatrix, overlay.x(), overlay.y(), overlay.z(),
                        0.66f, 0.44f, 0.90f, 0.5f, Set.of(), false);
            }
            hasColor = true;
            if (++overlayCount >= MAX_OVERLAYS_PER_FRAME) break;
        }
        if (hasTex) TEX_BUFFER.upload();
        if (hasColor) COLOR_BUFFER.upload();
        if (!hasTex) texDraw = null;
        if (!hasColor) colorDraw = null;
    }
    private static StagedVertexBuffer.Draw appendDraw(StagedVertexBuffer buffer, RenderPipeline pipeline) {
        VertexFormat format = pipeline.getVertexFormatBinding(0);
        assert format != null;
        PrimitiveTopology topology = pipeline.getPrimitiveTopology();
        return buffer.appendDraw(format, topology,
                topology == PrimitiveTopology.QUADS ? RenderSystem.getProjectionType().vertexSorting() : null);
    }
    private static void emitModel(VertexConsumer out, Matrix4fc matrix,
                                  BuildMateHologram.Voxel voxel, List<BuildMateBlockModels.Quad> quads) {
        float x = voxel.x(), y = voxel.y(), z = voxel.z();
        for (BuildMateBlockModels.Quad quad : quads) {
            float shade = quad.shade();
            float r = BLUE_R * shade, g = BLUE_G * shade, b = BLUE_B * shade;
            float[] pos = quad.pos();
            float[] uv = quad.uv();
            for (int i = 0; i < 4; i++) {
                out.addVertex(matrix, x + pos[i * 3], y + pos[i * 3 + 1], z + pos[i * 3 + 2])
                        .setColor(r, g, b, voxel.alpha())
                        .setUv(uv[i * 2], uv[i * 2 + 1]);
            }
        }
    }
    private static void emitCube(VertexConsumer out, Matrix4fc matrix, int x, int y, int z,
                                 float r, float g, float b, float a, Set<Long> occupied, boolean cull) {
        if (!cull || !occupied.contains(positionKey(x, y, z + 1)))
            quad(matrix, out, x, y, z + 1, x + 1, y, z + 1, x + 1, y + 1, z + 1, x, y + 1, z + 1, r * 0.82f, g * 0.82f, b * 0.82f, a);
        if (!cull || !occupied.contains(positionKey(x, y, z - 1)))
            quad(matrix, out, x + 1, y, z, x, y, z, x, y + 1, z, x + 1, y + 1, z, r * 0.82f, g * 0.82f, b * 0.82f, a);
        if (!cull || !occupied.contains(positionKey(x - 1, y, z)))
            quad(matrix, out, x, y, z, x, y, z + 1, x, y + 1, z + 1, x, y + 1, z, r * 0.68f, g * 0.68f, b * 0.68f, a);
        if (!cull || !occupied.contains(positionKey(x + 1, y, z)))
            quad(matrix, out, x + 1, y, z + 1, x + 1, y, z, x + 1, y + 1, z, x + 1, y + 1, z + 1, r * 0.68f, g * 0.68f, b * 0.68f, a);
        if (!cull || !occupied.contains(positionKey(x, y + 1, z)))
            quad(matrix, out, x, y + 1, z + 1, x + 1, y + 1, z + 1, x + 1, y + 1, z, x, y + 1, z, r, g, b, a);
        if (!cull || !occupied.contains(positionKey(x, y - 1, z)))
            quad(matrix, out, x, y, z, x + 1, y, z, x + 1, y, z + 1, x, y, z + 1, r * 0.55f, g * 0.55f, b * 0.55f, a);
    }
    private static void quad(Matrix4fc matrix, VertexConsumer out,
                             float x1, float y1, float z1, float x2, float y2, float z2,
                             float x3, float y3, float z3, float x4, float y4, float z4,
                             float r, float g, float b, float a) {
        out.addVertex(matrix, x1, y1, z1).setColor(r, g, b, a);
        out.addVertex(matrix, x2, y2, z2).setColor(r, g, b, a);
        out.addVertex(matrix, x3, y3, z3).setColor(r, g, b, a);
        out.addVertex(matrix, x4, y4, z4).setColor(r, g, b, a);
    }
    private static long positionKey(int x, int y, int z) {
        return (((long) x & 0x3FFFFFFL) << 38) | (((long) z & 0x3FFFFFFL) << 12) | ((long) y & 0xFFFL);
    }
    private static TextureResources blockAtlas() {
        var manager = Minecraft.getInstance().getAtlasManager();
        if (blockAtlasId == null && !atlasLookupFailed) {
            manager.forEach((id, atlas) -> {
                if (blockAtlasId != null) return;
                if (TextureAtlas.LOCATION_BLOCKS.equals(atlas.location())
                        || id.getPath().equals("blocks")
                        || id.getPath().contains("atlas/blocks")) {
                    blockAtlasId = id;
                }
            });
            if (blockAtlasId == null) atlasLookupFailed = true;
        }
        if (blockAtlasId == null) return null;
        try {
            return manager.getAtlasOrThrow(blockAtlasId).getTexture();
        } catch (RuntimeException exception) {
            blockAtlasId = null;
            atlasLookupFailed = false;
            return null;
        }
    }
    private static void draw(LevelTranslucentRenderContext context) {
        if (context.oitStage() != null) return;
        RenderPass renderPass = context.renderPass();
        if (texDraw != null) {
            StagedVertexBuffer.ExecuteInfo info = TEX_BUFFER.getExecuteInfo(texDraw);
            TextureResources atlas = blockAtlas();
            if (info != null && atlas != null) {
                renderPass.pushDebugGroup(() -> "BuildMate Hologram Textured");
                execute(renderPass, TEX_PIPELINE, info);
                renderPass.setUniform("Sampler0", atlas.textureView(), atlas.sampler());
                renderPass.drawIndexed(info.indexCount(), 1, info.firstIndex(), info.baseVertex(), 0);
                renderPass.popDebugGroup();
            }
        }
        if (colorDraw != null) {
            StagedVertexBuffer.ExecuteInfo info = COLOR_BUFFER.getExecuteInfo(colorDraw);
            if (info != null) {
                renderPass.pushDebugGroup(() -> "BuildMate Hologram Overlay");
                execute(renderPass, COLOR_PIPELINE, info);
                renderPass.drawIndexed(info.indexCount(), 1, info.firstIndex(), info.baseVertex(), 0);
                renderPass.popDebugGroup();
            }
        }
    }
    private static void execute(RenderPass renderPass, RenderPipeline pipeline, StagedVertexBuffer.ExecuteInfo info) {
        GpuBufferSlice dynamicTransforms = RenderSystem.getDynamicUniforms()
                .writeTransform(RenderSystem.getModelViewMatrixCopy(), COLOR_MODULATOR, MODEL_OFFSET, TEXTURE_MATRIX);
        renderPass.setPipeline(RenderSystem.getCompiledPipeline(pipeline, renderPass.activeSubpass()));
        RenderSystem.bindDefaultUniforms(renderPass);
        renderPass.setUniform("DynamicTransforms", dynamicTransforms);
        renderPass.setVertexBuffer(0, info.vertexBuffer().slice());
        renderPass.setIndexBuffer(info.indexBuffer(), info.indexType());
    }
}
'''
F["BuildMateScreen.java"] = r'''
package ru.buildmate.client;
import net.minecraft.client.gui.GuiGraphicsExtractor;
import net.minecraft.client.gui.components.Button;
import net.minecraft.client.gui.screens.Screen;
import net.minecraft.client.input.MouseButtonEvent;
import net.minecraft.network.chat.Component;
import java.io.IOException;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.List;
public final class BuildMateScreen extends Screen {
    private enum View { HUB, LIBRARY }
    private record Tile(int x, int y, int w, int h, int icon, String label, Runnable action) { }
    private record Row(int x, int y, int w, int h, Path file) { }
    private final Screen parent;
    private List<Path> files = List.of();
    private Path selectedFile;
    private BuildMateSchematicReader.Summary selectedSummary;
    private BuildMateSchematicReader.Blueprint selectedBlueprint;
    private String parseError = "";
    private String notice = "";
    private View view = View.HUB;
    private int page;
    private double mouseX;
    private double mouseY;
    private final List<Tile> tiles = new ArrayList<>();
    private final List<Row> rows = new ArrayList<>();
    public BuildMateScreen() { this(null); }
    public BuildMateScreen(Screen parent) {
        super(Component.translatable("buildmate.title"));
        this.parent = parent;
    }
    private int panelWidth() { return Math.min(560, Math.max(300, width - 20)); }
    private int panelHeight() { return Math.min(460, Math.max(300, height - 20)); }
    private int panelLeft() { return (width - panelWidth()) / 2; }
    private int panelTop() { return (height - panelHeight()) / 2; }
    private int logoScale() { return panelWidth() >= 340 ? 3 : 2; }
    private int rowsPerPage() {
        int bottom = panelTop() + panelHeight();
        int rowsY = panelTop() + 50;
        return Math.max(1, Math.min(8, (bottom - 192 - rowsY) / 26));
    }
    @Override
    protected void init() {
        files = BuildMateFiles.scan();
        clearWidgets();
        tiles.clear();
        rows.clear();
        int left = panelLeft();
        int top = panelTop();
        int panelW = panelWidth();
        int bottom = top + panelHeight();
        if (view == View.HUB) {
            int scale = logoScale();
            int tilesY = top + 16 + 7 * scale + 21;
            int gap = 8;
            int tileW = (panelW - 32 - gap * 2) / 3;
            int tileH = Math.max(54, Math.min(84, (panelHeight() - (tilesY - top) - 118) / 2));
            addTile(left + 16, tilesY, tileW, tileH, BuildMateIcons.BLUEPRINT, "Чертежи", () -> setView(View.LIBRARY));
            addTile(left + 16 + tileW + gap, tilesY, tileW, tileH, BuildMateIcons.SHULKER, "Материалы", this::openMaterials);
            addTile(left + 16 + (tileW + gap) * 2, tilesY, tileW, tileH, BuildMateIcons.MOVE, "Голограмма", this::openPlacement);
            int row2 = tilesY + tileH + gap;
            addTile(left + 16, row2, tileW, tileH, BuildMateIcons.GEAR, "Настройки",
                    () -> { if (minecraft != null) minecraft.setScreenAndShow(new BuildMateSettingsScreen(this)); });
            addTile(left + 16 + tileW + gap, row2, tileW, tileH, BuildMateIcons.FOLDER, "Папка", () -> {
                notice = BuildMateFiles.openFolder() ? "Открыта папка schematics рядом с mods"
                        : Component.translatable("buildmate.open_folder_error").getString();
            });
            addTile(left + 16 + (tileW + gap) * 2, row2, tileW, tileH, BuildMateIcons.REFRESH, "Обновить", () -> {
                files = BuildMateFiles.scan();
                notice = "Библиотека обновлена";
                rebuildWidgets();
            });
            addRenderableWidget(Button.builder(Component.translatable("buildmate.close"), button -> onClose())
                    .bounds(width / 2 - 68, bottom - 28, 136, 20).build());
        } else {
            int perPage = rowsPerPage();
            int pages = Math.max(1, (files.size() + perPage - 1) / perPage);
            page = Math.max(0, Math.min(page, pages - 1));
            int rowsY = top + 50;
            int start = page * perPage;
            int end = Math.min(files.size(), start + perPage);
            for (int i = start; i < end; i++) {
                rows.add(new Row(left + 16, rowsY + (i - start) * 26, panelW - 32, 24, files.get(i)));
            }
            int arrowY = bottom - 186;
            addRenderableWidget(Button.builder(Component.literal("◀"), button -> {
                page = Math.max(0, page - 1); rebuildWidgets();
            }).bounds(left + 16, arrowY, 30, 20).build());
            addRenderableWidget(Button.builder(Component.literal("▶"), button -> {
                page = Math.min(pages - 1, page + 1); rebuildWidgets();
            }).bounds(left + panelW - 46, arrowY, 30, 20).build());
            int inner = panelW - 32;
            int gap = 8;
            int buttonW = (inner - gap) / 2;
            int row1 = bottom - 106;
            addRenderableWidget(Button.builder(Component.literal(selectedFile != null && BuildMateHologram.isActive(selectedFile)
                            ? "Скрыть выбранную" : "Показать выбранную"), button -> toggleSelectedHologram())
                    .bounds(left + 16, row1, buttonW, 20).build());
            addRenderableWidget(Button.builder(Component.literal("Настройки голограммы"), button -> openPlacement())
                    .bounds(left + 16 + buttonW + gap, row1, buttonW, 20).build());
            int row2 = bottom - 80;
            addRenderableWidget(Button.builder(Component.literal("Материалы и шалкеры"), button -> openMaterials())
                    .bounds(left + 16, row2, buttonW, 20).build());
            addRenderableWidget(Button.builder(Component.translatable("buildmate.refresh"), button -> {
                files = BuildMateFiles.scan(); notice = "Библиотека обновлена"; rebuildWidgets();
            }).bounds(left + 16 + buttonW + gap, row2, buttonW, 20).build());
            int row3 = bottom - 54;
            addRenderableWidget(Button.builder(Component.literal("← В меню"), button -> setView(View.HUB))
                    .bounds(left + 16, row3, buttonW, 20).build());
            addRenderableWidget(Button.builder(Component.translatable("buildmate.close"), button -> onClose())
                    .bounds(left + 16 + buttonW + gap, row3, buttonW, 20).build());
        }
    }
    private void addTile(int x, int y, int w, int h, int icon, String label, Runnable action) {
        tiles.add(new Tile(x, y, w, h, icon, label, action));
    }
    private void setView(View next) { view = next; page = 0; rebuildWidgets(); }
    private void toggleSelectedHologram() {
        if (selectedFile == null) {
            notice = "Сначала выбери чертёж";
        } else {
            try {
                if (BuildMateHologram.isActive(selectedFile)) {
                    BuildMateHologram.deactivate(selectedFile);
                    notice = "Голограмма убрана";
                } else if (minecraft != null && minecraft.player != null) {
                    BuildMateHologram.activate(selectedFile, minecraft.player, selectedBlueprint);
                    notice = "Голограмма добавлена";
                    BuildMateHud.showPlacementHint(selectedFile.getFileName().toString());
                } else {
                    notice = "Сначала войди в мир";
                }
            } catch (IOException | RuntimeException exception) {
                notice = "Ошибка чтения чертежа";
                parseError = exception.getMessage() == null ? "Неизвестная ошибка" : exception.getMessage();
            }
        }
        rebuildWidgets();
    }
    private void openPlacement() {
        if (selectedFile != null && BuildMateHologram.isActive(selectedFile)) BuildMateHologram.focus(selectedFile);
        if (!BuildMateHologram.hasFocused()) {
            notice = "Сначала покажи голограмму";
            rebuildWidgets();
            return;
        }
        if (minecraft != null) minecraft.setScreenAndShow(new BuildMatePlacementScreen(this));
    }
    private void openMaterials() {
        if (selectedFile == null || selectedSummary == null) {
            notice = "Сначала выбери чертёж";
            rebuildWidgets();
            return;
        }
        if (minecraft != null) minecraft.setScreenAndShow(new BuildMateMaterialsScreen(selectedFile, selectedSummary, this));
    }
    private void selectFile(Path file) {
        selectedFile = file;
        BuildMateHologram.focus(file);
        selectedSummary = null;
        selectedBlueprint = null;
        parseError = "";
        try {
            selectedBlueprint = BuildMateSchematicReader.readBlueprint(file);
            selectedSummary = selectedBlueprint.summary();
        } catch (IOException | RuntimeException exception) {
            parseError = exception.getMessage() == null ? "Не удалось прочитать файл." : exception.getMessage();
        }
        rebuildWidgets();
    }
    @Override
    public void mouseMoved(double x, double y) { mouseX = x; mouseY = y; super.mouseMoved(x, y); }
    @Override
    public boolean mouseClicked(MouseButtonEvent event, boolean doubleClick) {
        if (event.isLeftMouse()) {
            for (Tile tile : tiles) {
                if (inside(tile.x(), tile.y(), tile.w(), tile.h(), event.x(), event.y())) {
                    tile.action().run();
                    return true;
                }
            }
            for (Row row : rows) {
                if (inside(row.x(), row.y(), row.w(), row.h(), event.x(), event.y())) {
                    selectFile(row.file());
                    if (doubleClick) toggleSelectedHologram();
                    return true;
                }
            }
        }
        return super.mouseClicked(event, doubleClick);
    }
    private static boolean inside(int x, int y, int w, int h, double mx, double my) {
        return mx >= x && mx < x + w && my >= y && my < y + h;
    }
    @Override
    public void extractRenderState(GuiGraphicsExtractor graphics) {
        int left = panelLeft();
        int top = panelTop();
        int panelW = panelWidth();
        int panelH = panelHeight();
        int bottom = top + panelH;
        graphics.fill(0, 0, width, height, BuildMateGui.dim());
        BuildMateGui.panel(graphics, left, top, panelW, panelH);
        BuildMateGui.accentLine(graphics, left + 1, top + 1, panelW - 2);
        if (view == View.HUB) drawHub(graphics, left, top, panelW, panelH, bottom);
        else drawLibrary(graphics, left, top, panelW, bottom);
        if (!notice.isBlank()) {
            graphics.centeredText(font, Component.literal(BuildMateGui.fit(font, notice, panelW - 36)),
                    width / 2, bottom - (view == View.HUB ? 44 : 116), BuildMateGui.gold());
        }
        super.extractRenderState(graphics);
    }
    private void drawHub(GuiGraphicsExtractor graphics, int left, int top, int panelW, int panelH, int bottom) {
        int scale = logoScale();
        BuildMateGui.logo(graphics, width / 2, top + 16, scale);
        graphics.text(font, Component.literal("0.3.0"),
                width / 2 + BuildMateGui.logoWidth(scale) / 2 + 4, top + 16 + 7 * scale - 8, BuildMateGui.gold());
        graphics.centeredText(font, Component.translatable("buildmate.subtitle"),
                width / 2, top + 16 + 7 * scale + 6, BuildMateGui.muted());
        long now = System.currentTimeMillis();
        for (Tile tile : tiles) {
            boolean hover = inside(tile.x(), tile.y(), tile.w(), tile.h(), mouseX, mouseY);
            BuildMateGui.inset(graphics, tile.x(), tile.y(), tile.w(), tile.h());
            if (hover) {
                graphics.fill(tile.x() + 1, tile.y() + 1, tile.x() + tile.w() - 1, tile.y() + tile.h() - 1, 0x1AFFFFFF);
                graphics.outline(tile.x(), tile.y(), tile.w(), tile.h(), BuildMateGui.gold());
            }
            int iconScale = 2;
            int bob = hover ? (int) Math.round(Math.sin(now / 170.0) * 1.5) : 0;
            int ix = tile.x() + (tile.w() - 16 * iconScale) / 2;
            int iy = tile.y() + Math.max(6, (tile.h() - 16 * iconScale - 14) / 2) - bob;
            BuildMateIcons.draw(graphics, tile.icon(), ix, iy, iconScale);
            graphics.centeredText(font, Component.literal(tile.label()),
                    tile.x() + tile.w() / 2, tile.y() + tile.h() - 13,
                    hover ? BuildMateGui.text() : BuildMateGui.muted());
        }
        int statusY = top + 16 + 7 * scale + 21 + 2 * Math.max(54, Math.min(84, (panelH - (16 + 7 * scale + 21) - 118) / 2)) + 8 + 6;
        int statusH = Math.max(30, bottom - 52 - statusY);
        BuildMateGui.inset(graphics, left + 16, statusY, panelW - 32, statusH);
        graphics.text(font, Component.literal("Схем: " + files.size() + "   ·   В мире: " + BuildMateHologram.activeCount()),
                left + 24, statusY + 6, BuildMateGui.text());
        String second = selectedSummary != null
                ? "Выбрано: " + selectedSummary.name()
                : (files.isEmpty() ? "Добавь .litematic или .schem в папку schematics и нажми «Обновить»"
                        : "Открой «Чертежи», чтобы выбрать постройку");
        graphics.text(font, Component.literal(BuildMateGui.fit(font, second, panelW - 52)),
                left + 24, statusY + 19, BuildMateGui.muted());
        if (BuildMateHologram.hasFocused() && BuildMateConfig.verificationEnabled() && statusH >= 44) {
            BuildMateHologram.Progress progress = BuildMateHologram.focusedProgress();
            int percent = Math.round(progress.fraction() * 100f);
            graphics.text(font, Component.literal("Построено: " + progress.correct() + "/" + progress.total()
                    + " · " + percent + "%"), left + 24, statusY + 32, BuildMateGui.blue());
            BuildMateGui.progressBar(graphics, left + 24, statusY + 44, panelW - 52, 6,
                    progress.fraction(), BuildMateGui.blue());
        } else if (!BuildMateConfig.welcomeCompleted() && statusH >= 44) {
            graphics.text(font, Component.literal(BuildMateGui.fit(font,
                    "Подсказка: клавиша " + BuildMateClient.keyLabelOpen() + " открывает это меню в любой момент.",
                    panelW - 52)), left + 24, statusY + 32, BuildMateGui.goldDim());
        }
    }
    private void drawLibrary(GuiGraphicsExtractor graphics, int left, int top, int panelW, int bottom) {
        graphics.centeredText(font, Component.translatable("buildmate.library"), width / 2, top + 14, BuildMateGui.gold());
        graphics.centeredText(font, Component.literal("Чертежей: " + files.size() + "   ·   В мире: "
                + BuildMateHologram.activeCount()), width / 2, top + 30, BuildMateGui.muted());
        if (rows.isEmpty()) {
            BuildMateGui.inset(graphics, left + 16, top + 50, panelW - 32, 70);
            graphics.centeredText(font, Component.translatable("buildmate.empty"), width / 2, top + 66, BuildMateGui.text());
            graphics.centeredText(font, Component.translatable("buildmate.empty_hint_short"), width / 2, top + 82, BuildMateGui.muted());
            graphics.centeredText(font, Component.literal("Папка: schematics · рядом с mods"), width / 2, top + 98, BuildMateGui.gold());
        }
        for (Row row : rows) {
            boolean hover = inside(row.x(), row.y(), row.w(), row.h(), mouseX, mouseY);
            boolean selected = row.file().equals(selectedFile);
            boolean active = BuildMateHologram.isActive(row.file());
            BuildMateGui.inset(graphics, row.x(), row.y(), row.w(), row.h());
            if (hover) graphics.fill(row.x() + 1, row.y() + 1, row.x() + row.w() - 1, row.y() + row.h() - 1, 0x1AFFFFFF);
            if (selected) graphics.outline(row.x(), row.y(), row.w(), row.h(), BuildMateGui.gold());
            BuildMateIcons.draw(graphics, active ? BuildMateIcons.EYE : BuildMateIcons.BLUEPRINT, row.x() + 5, row.y() + 4, 1);
            String name = row.file().getFileName().toString();
            graphics.text(font, Component.literal(BuildMateGui.fit(font, name, row.w() - 60)),
                    row.x() + 26, row.y() + 8, selected ? BuildMateGui.text() : BuildMateGui.muted());
            if (active) graphics.text(font, Component.literal("◆"), row.x() + row.w() - 16, row.y() + 8, BuildMateGui.gold());
        }
        int perPage = rowsPerPage();
        int pages = Math.max(1, (files.size() + perPage - 1) / perPage);
        graphics.centeredText(font, Component.literal("Страница " + (page + 1) + "/" + pages), width / 2, bottom - 180, BuildMateGui.muted());
        int detailY = bottom - 164;
        BuildMateGui.inset(graphics, left + 16, detailY, panelW - 32, 52);
        if (selectedSummary != null) {
            graphics.fill(left + 16, detailY, left + 19, detailY + 52, BuildMateGui.gold());
            graphics.text(font, Component.literal(BuildMateGui.fit(font, "Выбрано: " + selectedSummary.name(), panelW - 56)),
                    left + 26, detailY + 6, BuildMateGui.text());
            graphics.text(font, Component.literal("Размер: " + selectedSummary.width() + " × "
                    + selectedSummary.height() + " × " + selectedSummary.length()), left + 26, detailY + 20, BuildMateGui.muted());
            graphics.text(font, Component.literal("Блоков: " + selectedSummary.blockCount()
                    + "  ·  Материалов: " + selectedSummary.materials().size()), left + 26, detailY + 34, BuildMateGui.blue());
            if (selectedSummary.unknownBlockCount() > 0) {
                graphics.text(font, Component.literal("Неизвестных: " + selectedSummary.unknownBlockCount()),
                        left + panelW - 130, detailY + 34, BuildMateGui.purple());
            }
        } else if (selectedFile != null && !parseError.isBlank()) {
            graphics.fill(left + 16, detailY, left + 19, detailY + 52, BuildMateGui.red());
            graphics.text(font, Component.literal("Не удалось прочитать чертёж"), left + 26, detailY + 6, BuildMateGui.red());
            graphics.textWithWordWrap(font, Component.literal(BuildMateGui.fit(font, parseError, 220)),
                    left + 26, detailY + 20, panelW - 56, BuildMateGui.muted());
        } else {
            graphics.text(font, Component.literal(BuildMateGui.fit(font,
                    "Выбери чертёж: один клик — выбрать, двойной — показать голограмму.", panelW - 56)),
                    left + 26, detailY + 20, BuildMateGui.muted());
        }
    }
    @Override
    public void onClose() {
        BuildMateConfig.completeWelcome();
        if (minecraft != null) minecraft.setScreenAndShow(parent);
    }
}
'''
F["BuildMateMaterialsScreen.java"] = r'''
package ru.buildmate.client;
import net.minecraft.client.Minecraft;
import net.minecraft.client.gui.GuiGraphicsExtractor;
import net.minecraft.client.gui.components.Button;
import net.minecraft.client.gui.screens.Screen;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.network.chat.Component;
import net.minecraft.resources.Identifier;
import net.minecraft.world.item.Item;
import net.minecraft.world.item.ItemStack;
import java.io.IOException;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.Comparator;
import java.util.HashMap;
import java.util.List;
import java.util.Map;
public final class BuildMateMaterialsScreen extends Screen {
    private enum View { MATERIALS, SHULKERS, STOCK }
    private final Path sourceFile;
    private final BuildMateSchematicReader.Summary summary;
    private final Screen parent;
    private BuildMateInventoryScanner.Snapshot inventory;
    private BuildMateMaterialPlanner.Plan plan;
    private View view = View.MATERIALS;
    private int page;
    private String notice = "";
    private final Map<String, ItemStack> icons = new HashMap<>();
    public BuildMateMaterialsScreen(Path sourceFile, BuildMateSchematicReader.Summary summary, Screen parent) {
        super(Component.literal("BuildMate — материалы"));
        this.sourceFile = sourceFile;
        this.summary = summary;
        this.parent = parent;
        refreshInventory();
    }
    private int panelWidth() { return Math.min(620, Math.max(300, width - 20)); }
    private int panelLeft() { return (width - panelWidth()) / 2; }
    private void refreshInventory() {
        inventory = BuildMateInventoryScanner.scan(Minecraft.getInstance().player);
        plan = BuildMateMaterialPlanner.create(summary, inventory, BuildMateMaterialsScreen::stackSizeFor);
    }
    private static int stackSizeFor(String itemId) {
        Identifier id = Identifier.tryParse(itemId);
        if (id == null) return 64;
        Item item = BuiltInRegistries.ITEM.getOptional(id).orElse(null);
        return item == null ? 64 : item.getDefaultMaxStackSize();
    }
    private ItemStack icon(String id) {
        return icons.computeIfAbsent(id, key -> {
            Identifier parsed = Identifier.tryParse(key);
            if (parsed == null) return ItemStack.EMPTY;
            Item item = BuiltInRegistries.ITEM.getOptional(parsed).orElse(null);
            return item == null ? ItemStack.EMPTY : item.getDefaultInstance();
        });
    }
    private String displayName(String id) {
        ItemStack stack = icon(id);
        if (!stack.isEmpty()) return stack.getHoverName().getString();
        int separator = id.indexOf(':');
        return separator >= 0 ? id.substring(separator + 1) : id;
    }
    private int pages() {
        if (view == View.MATERIALS) {
            int perPage = materialsPerPage();
            return Math.max(1, (plan.materials().size() + perPage - 1) / perPage);
        }
        if (view == View.SHULKERS) return Math.max(1, plan.boxes().size());
        return Math.max(1, inventory.shulkers().size());
    }
    private int materialsPerPage() {
        int panelW = panelWidth();
        int cols = panelW >= 560 ? 4 : panelW >= 420 ? 3 : 2;
        int contentTop = 102;
        int contentBottom = height - 58;
        int rows = Math.max(1, (contentBottom - contentTop - 18) / 40);
        return cols * rows;
    }
    @Override
    protected void init() {
        clearWidgets();
        int panelW = panelWidth();
        int left = panelLeft();
        int top = 12;
        int inner = panelW - 32;
        int gap = 6;
        int tabW = (inner - gap * 2) / 3;
        int tabY = top + 28;
        addRenderableWidget(Button.builder(Component.literal("Материалы"), b -> setView(View.MATERIALS))
                .bounds(left + 16, tabY, tabW, 18).build());
        addRenderableWidget(Button.builder(Component.literal("Шалкеры"), b -> setView(View.SHULKERS))
                .bounds(left + 16 + tabW + gap, tabY, tabW, 18).build());
        addRenderableWidget(Button.builder(Component.literal("Запасы"), b -> setView(View.STOCK))
                .bounds(left + 16 + (tabW + gap) * 2, tabY, tabW, 18).build());
        int actionY = top + 50;
        int actionW = (inner - gap * 3) / 4;
        addRenderableWidget(Button.builder(Component.literal("Обновить"), b -> {
            refreshInventory(); notice = "Инвентарь обновлён"; rebuildWidgets();
        }).bounds(left + 16, actionY, actionW, 16).build());
        addRenderableWidget(Button.builder(Component.literal("Сохранить"), b -> savePlan())
                .bounds(left + 16 + actionW + gap, actionY, actionW, 16).build());
        addRenderableWidget(Button.builder(Component.literal("Папка"), b -> {
            notice = BuildMateFiles.openMaterialPlansFolder() ? "Папка планов открыта" : "Не удалось открыть папку";
            rebuildWidgets();
        }).bounds(left + 16 + (actionW + gap) * 2, actionY, actionW, 16).build());
        addRenderableWidget(Button.builder(Component.literal("Вернуться"), b -> onClose())
                .bounds(left + 16 + (actionW + gap) * 3, actionY, actionW, 16).build());
        int navY = height - 30;
        int navW = Math.min(120, (panelW - 48) / 2);
        String leftLabel = view == View.SHULKERS ? "◀ Шалкер" : "◀";
        String rightLabel = view == View.SHULKERS ? "Шалкер ▶" : "▶";
        addRenderableWidget(Button.builder(Component.literal(leftLabel), b -> {
            page = Math.max(0, page - 1); rebuildWidgets();
        }).bounds(left + 16, navY, navW, 20).build());
        addRenderableWidget(Button.builder(Component.literal(rightLabel), b -> {
            page = Math.min(pages() - 1, page + 1); rebuildWidgets();
        }).bounds(left + panelW - 16 - navW, navY, navW, 20).build());
    }
    private void setView(View next) { view = next; page = 0; rebuildWidgets(); }
    private void savePlan() {
        try {
            String content = BuildMateMaterialPlanner.toText(summary, inventory, plan);
            Path saved = BuildMateFiles.saveMaterialPlan(sourceFile, content);
            notice = "План сохранён: " + saved.getFileName();
        } catch (IOException exception) {
            notice = "Не удалось сохранить план";
        }
        rebuildWidgets();
    }
    @Override
    public void extractRenderState(GuiGraphicsExtractor graphics) {
        int panelW = panelWidth();
        int left = panelLeft();
        int top = 12;
        int bottom = height - 12;
        graphics.fill(0, 0, width, height, BuildMateGui.dim());
        BuildMateGui.panel(graphics, left, top, panelW, bottom - top);
        BuildMateGui.accentLine(graphics, left + 1, top + 1, panelW - 2);
        graphics.centeredText(font, Component.literal("BuildMate — подготовка ресурсов"), width / 2, top + 4, BuildMateGui.text());
        String fileName = summary == null ? "Чертёж не выбран" : summary.name();
        graphics.centeredText(font, Component.literal(BuildMateGui.fit(font, fileName, panelW - 40)), width / 2, top + 16, BuildMateGui.muted());
        long carried = plan.totalDirect() + plan.totalInShulkers();
        String summaryLine = "Нужно: " + plan.totalRequired() + " · С собой: " + carried
                + " · Не хватает: " + plan.totalMissing() + " · Шалкеров: " + plan.shulkerCount();
        graphics.centeredText(font, Component.literal(BuildMateGui.fit(font, summaryLine, panelW - 36)),
                width / 2, top + 70, BuildMateGui.gold());
        int contentTop = top + 90;
        if (view == View.MATERIALS) drawMaterials(graphics, left, panelW, contentTop);
        else if (view == View.SHULKERS) drawShulkerPlan(graphics, left, panelW, contentTop);
        else drawStock(graphics, left, panelW, contentTop);
        graphics.centeredText(font, Component.literal("Стр. " + (page + 1) + "/" + pages()),
                width / 2, height - 52, BuildMateGui.muted());
        if (!notice.isBlank()) {
            graphics.centeredText(font, Component.literal(BuildMateGui.fit(font, notice, panelW - 36)),
                    width / 2, height - 42, BuildMateGui.gold());
        }
        super.extractRenderState(graphics);
    }
    private void drawMaterials(GuiGraphicsExtractor graphics, int left, int panelW, int contentTop) {
        int cols = panelW >= 560 ? 4 : panelW >= 420 ? 3 : 2;
        int gap = 6;
        int cardW = (panelW - 32 - (cols - 1) * gap) / cols;
        int cardH = 40;
        int contentBottom = height - 58;
        int rows = Math.max(1, (contentBottom - contentTop - 18) / cardH);
        int perPage = cols * rows;
        int start = page * perPage;
        int end = Math.min(plan.materials().size(), start + perPage);
        for (int i = start; i < end; i++) {
            BuildMateMaterialPlanner.MaterialLine line = plan.materials().get(i);
            int idx = i - start;
            int x = left + 16 + (idx % cols) * (cardW + gap);
            int y = contentTop + (idx / cols) * cardH;
            BuildMateGui.inset(graphics, x, y, cardW, cardH - 2);
            ItemStack stack = icon(line.itemId());
            if (!stack.isEmpty()) graphics.item(stack, x + 4, y + 4);
            else BuildMateIcons.draw(graphics, BuildMateIcons.CROSS, x + 4, y + 4, 1);
            String name = BuildMateGui.fit(font, displayName(line.itemId()), cardW - 28);
            graphics.text(font, Component.literal(name), x + 24, y + 4, BuildMateGui.text());
            long have = line.inInventory() + line.inShulkers();
            graphics.text(font, Component.literal("нужно " + line.required()), x + 24, y + 16, BuildMateGui.muted());
            int missingColor = line.missing() == 0 ? BuildMateGui.green() : BuildMateGui.orange();
            graphics.text(font, Component.literal(line.missing() == 0 ? "✓" : "−" + line.missing()),
                    x + cardW - 24, y + 16, missingColor);
            float frac = line.required() <= 0 ? 1f : Math.min(1f, have / (float) line.required());
            BuildMateGui.progressBar(graphics, x + 4, y + 30, cardW - 8, 4, frac, missingColor);
        }
        if (plan.materials().isEmpty()) {
            graphics.centeredText(font, Component.literal("В этом чертеже нет материалов."), width / 2, contentTop + 20, BuildMateGui.muted());
        }
    }
    private void drawShulkerPlan(GuiGraphicsExtractor graphics, int left, int panelW, int contentTop) {
        if (plan.boxes().isEmpty()) {
            BuildMateIcons.draw(graphics, BuildMateIcons.CHECK, width / 2 - 24, contentTop + 4, 3);
            graphics.centeredText(font, Component.literal("Новые шалкеры не нужны!"), width / 2, contentTop + 56, BuildMateGui.green());
            graphics.centeredText(font, Component.literal("Все нужные материалы уже есть с собой."), width / 2, contentTop + 70, BuildMateGui.muted());
            return;
        }
        int safePage = Math.min(page, plan.boxes().size() - 1);
        BuildMateMaterialPlanner.ShulkerBox box = plan.boxes().get(safePage);
        graphics.centeredText(font, Component.literal("Шалкер " + box.number() + " из " + plan.boxes().size()),
                width / 2, contentTop, BuildMateGui.gold());
        graphics.centeredText(font, Component.literal(box.stacks().size() + "/27 слотов · предметов: " + box.totalItems()),
                width / 2, contentTop + 12, BuildMateGui.muted());
        int gridW = 9 * 18;
        int gx = width / 2 - gridW / 2;
        int gy = contentTop + 24;
        BuildMateGui.inset(graphics, gx - 8, gy - 8, gridW + 16, 3 * 18 + 16);
        for (int i = 0; i < 27; i++) {
            int sx = gx + (i % 9) * 18;
            int sy = gy + (i / 9) * 18;
            BuildMateGui.slot(graphics, sx, sy, 18);
            if (i < box.stacks().size()) {
                BuildMateMaterialPlanner.PackedStack packed = box.stacks().get(i);
                ItemStack stack = icon(packed.itemId());
                if (!stack.isEmpty()) {
                    graphics.item(stack, sx + 1, sy + 1);
                    graphics.itemDecorations(font, stack, sx + 1, sy + 1, Integer.toString(packed.count()));
                }
            }
        }
        String hint = box.number() <= plan.emptyShulkerBoxesAvailable()
                ? "Можно взять пустой шалкер из инвентаря."
                : "Понадобится дополнительный пустой шалкер.";
        graphics.centeredText(font, Component.literal(BuildMateGui.fit(font, hint, panelW - 40)),
                width / 2, gy + 3 * 18 + 10, BuildMateGui.muted());
    }
    private void drawStock(GuiGraphicsExtractor graphics, int left, int panelW, int contentTop) {
        if (inventory.shulkers().isEmpty()) {
            graphics.centeredText(font, Component.literal("Шалкеров при себе пока нет."), width / 2, contentTop + 20, BuildMateGui.muted());
            return;
        }
        int safePage = Math.min(page, inventory.shulkers().size() - 1);
        BuildMateInventoryScanner.ShulkerContents shulker = inventory.shulkers().get(safePage);
        graphics.centeredText(font, Component.literal(displayName(shulker.itemId()) + " · слот " + shulker.inventorySlot()),
                width / 2, contentTop, BuildMateGui.gold());
        graphics.centeredText(font, Component.literal("Предметов внутри: " + shulker.totalItems()),
                width / 2, contentTop + 12, BuildMateGui.muted());
        List<BuildMateMaterialPlanner.PackedStack> chunks = new ArrayList<>();
        shulker.materials().entrySet().stream()
                .sorted(Map.Entry.<String, Long>comparingByValue(Comparator.reverseOrder())
                        .thenComparing(Map.Entry.comparingByKey()))
                .forEach(entry -> {
                    long remaining = entry.getValue();
                    int max = stackSizeFor(entry.getKey());
                    while (remaining > 0 && chunks.size() < 27) {
                        int count = (int) Math.min(remaining, max);
                        chunks.add(new BuildMateMaterialPlanner.PackedStack(entry.getKey(), count, max));
                        remaining -= count;
                    }
                });
        int gridW = 9 * 18;
        int gx = width / 2 - gridW / 2;
        int gy = contentTop + 24;
        BuildMateGui.inset(graphics, gx - 8, gy - 8, gridW + 16, 3 * 18 + 16);
        for (int i = 0; i < 27; i++) {
            int sx = gx + (i % 9) * 18;
            int sy = gy + (i / 9) * 18;
            BuildMateGui.slot(graphics, sx, sy, 18);
            if (i < chunks.size()) {
                BuildMateMaterialPlanner.PackedStack packed = chunks.get(i);
                ItemStack stack = icon(packed.itemId());
                if (!stack.isEmpty()) {
                    graphics.item(stack, sx + 1, sy + 1);
                    graphics.itemDecorations(font, stack, sx + 1, sy + 1, Integer.toString(packed.count()));
                }
            }
        }
        String hint = shulker.totalItems() == 0 ? "Пустой шалкер — доступен для плана." : "Содержимое переносимого шалкера.";
        graphics.centeredText(font, Component.literal(hint), width / 2, gy + 3 * 18 + 10, BuildMateGui.muted());
    }
    @Override
    public void onClose() {
        if (minecraft != null) minecraft.setScreenAndShow(parent);
    }
}
'''
F["BuildMatePlacementScreen.java"] = r'''
package ru.buildmate.client;
import net.minecraft.client.gui.GuiGraphicsExtractor;
import net.minecraft.client.gui.components.Button;
import net.minecraft.client.gui.screens.Screen;
import net.minecraft.network.chat.Component;
public final class BuildMatePlacementScreen extends Screen {
    private final Screen parent;
    private String notice = "";
    public BuildMatePlacementScreen(Screen parent) {
        super(Component.literal("BuildMate — размещение"));
        this.parent = parent;
    }
    private int panelWidth() { return Math.min(460, Math.max(300, width - 20)); }
    private int panelHeight() { return Math.min(440, Math.max(300, height - 16)); }
    private int panelLeft() { return (width - panelWidth()) / 2; }
    private int panelTop() { return (height - panelHeight()) / 2; }
    @Override
    protected void init() {
        clearWidgets();
        int panelW = panelWidth();
        int panelH = panelHeight();
        int left = panelLeft();
        int top = panelTop();
        int inner = panelW - 32;
        int gap = 8;
        int buttonWidth = (inner - gap) / 2;
        int rowStep = Math.max(18, Math.min(24, (panelH - 150) / 9));
        int buttonHeight = Math.min(20, rowStep);
        int y = top + 96;
        addRow(left, y, buttonWidth, gap, buttonHeight, "Вперёд", "Назад",
                () -> move(0, 1), () -> move(0, -1)); y += rowStep;
        addRow(left, y, buttonWidth, gap, buttonHeight, "Влево", "Вправо",
                () -> move(-1, 0), () -> move(1, 0)); y += rowStep;
        addRow(left, y, buttonWidth, gap, buttonHeight, "Выше", "Ниже",
                () -> BuildMateHologram.moveFocused(0, 1, 0),
                () -> BuildMateHologram.moveFocused(0, -1, 0)); y += rowStep;
        addRow(left, y, buttonWidth, gap, buttonHeight, "Поворот −90°", "Поворот +90°",
                () -> BuildMateHologram.rotateFocused(-1), () -> BuildMateHologram.rotateFocused(1)); y += rowStep;
        addRow(left, y, buttonWidth, gap, buttonHeight, "Слой −", "Слой +",
                () -> BuildMateHologram.changeLayerFocused(-1),
                () -> BuildMateHologram.changeLayerFocused(1)); y += rowStep;
        addRow(left, y, buttonWidth, gap, buttonHeight, "Прозрачнее", "Плотнее",
                () -> BuildMateHologram.adjustOpacityFocused(-0.05f),
                () -> BuildMateHologram.adjustOpacityFocused(0.05f)); y += rowStep;
        addRow(left, y, buttonWidth, gap, buttonHeight, "Сбросить", "Скрыть / показать",
                () -> {
                    if (BuildMateHologram.isFocusedLocked()) notice = "Сначала снимите закрепление";
                    else {
                        if (minecraft != null) BuildMateHologram.resetFocusedPosition(minecraft.player);
                        notice = "Размещение сброшено";
                    }
                }, BuildMateHologram::toggleFocusedVisibility); y += rowStep;
        addRow(left, y, buttonWidth, gap, buttonHeight,
                BuildMateHologram.isFocusedLocked() ? "Снять закрепление" : "Закрепить",
                BuildMateConfig.verificationEnabled() ? "Проверка: вкл." : "Проверка: выкл.",
                BuildMateHologram::toggleFocusedLock,
                BuildMateConfig::toggleVerification); y += rowStep;
        addRow(left, y, buttonWidth, gap, buttonHeight,
                BuildMateConfig.onlyAvailable() ? "Только доступные: вкл." : "Только доступные: выкл.",
                "К списку чертежей",
                BuildMateConfig::toggleOnlyAvailable,
                () -> { if (minecraft != null) minecraft.setScreenAndShow(parent); });
        addRenderableWidget(Button.builder(Component.literal("Готово"), button -> onClose())
                .bounds(width / 2 - 68, top + panelH - 28, 136, 20).build());
    }
    private void move(int strafe, int forward) {
        if (minecraft != null) BuildMateHologram.moveFocusedRelative(minecraft.player, strafe, forward);
    }
    private void addRow(int left, int y, int buttonWidth, int gap, int buttonHeight,
                        String leftLabel, String rightLabel, Runnable leftAction, Runnable rightAction) {
        addRenderableWidget(Button.builder(Component.literal(leftLabel), button -> {
            leftAction.run();
            notice = leftLabel;
            rebuildWidgets();
        }).bounds(left + 16, y, buttonWidth, buttonHeight).build());
        addRenderableWidget(Button.builder(Component.literal(rightLabel), button -> {
            rightAction.run();
            notice = rightLabel;
            rebuildWidgets();
        }).bounds(left + 16 + buttonWidth + gap, y, buttonWidth, buttonHeight).build());
    }
    @Override
    public void extractRenderState(GuiGraphicsExtractor graphics) {
        int panelW = panelWidth();
        int panelH = panelHeight();
        int left = panelLeft();
        int top = panelTop();
        graphics.fill(0, 0, width, height, BuildMateGui.dim());
        BuildMateGui.panel(graphics, left, top, panelW, panelH);
        BuildMateGui.accentLine(graphics, left + 1, top + 1, panelW - 2);
        graphics.centeredText(font, Component.literal("Настройки голограммы"), width / 2, top + 12, BuildMateGui.text());
        graphics.centeredText(font, Component.literal(BuildMateGui.fit(font, BuildMateHologram.focusedFileName(), panelW - 36)),
                width / 2, top + 26, BuildMateGui.muted());
        graphics.centeredText(font, Component.literal(BuildMateGui.fit(font, BuildMateHologram.focusedPlacementStatus(), panelW - 36)),
                width / 2, top + 40, BuildMateGui.gold());
        if (BuildMateConfig.verificationEnabled()) {
            BuildMateHologram.Progress progress = BuildMateHologram.focusedProgress();
            int percent = Math.round(progress.fraction() * 100f);
            graphics.centeredText(font, Component.literal("Построено: " + progress.correct() + "/" + progress.total() + " · " + percent + "%"),
                    width / 2, top + 54, BuildMateGui.blue());
            BuildMateGui.progressBar(graphics, left + 24, top + 66, panelW - 48, 6, progress.fraction(), BuildMateGui.blue());
            graphics.centeredText(font, Component.literal("Не тот блок: " + progress.wrong() + " · Лишние: " + progress.extra()),
                    width / 2, top + 76, BuildMateGui.muted());
        } else {
            graphics.centeredText(font, Component.literal("Проверка постройки выключена"), width / 2, top + 60, BuildMateGui.muted());
        }
        String helper = notice.isBlank() ? "Перемещение меняет положение на один блок за нажатие." : notice;
        graphics.centeredText(font, Component.literal(BuildMateGui.fit(font, helper, panelW - 36)),
                width / 2, top + panelH - 40, notice.isBlank() ? BuildMateGui.muted() : BuildMateGui.gold());
        super.extractRenderState(graphics);
    }
    @Override
    public void onClose() {
        if (minecraft != null) minecraft.setScreenAndShow(parent);
    }
}
'''
F["BuildMateSettingsScreen.java"] = r'''
package ru.buildmate.client;
import net.minecraft.client.gui.GuiGraphicsExtractor;
import net.minecraft.client.gui.components.Button;
import net.minecraft.client.gui.screens.Screen;
import net.minecraft.network.chat.Component;
public final class BuildMateSettingsScreen extends Screen {
    private final Screen parent;
    public BuildMateSettingsScreen(Screen parent) {
        super(Component.literal("BuildMate — настройки"));
        this.parent = parent;
    }
    @Override
    protected void init() {
        clearWidgets();
        int panelWidth = Math.min(420, Math.max(300, width - 24));
        int panelHeight = Math.min(340, Math.max(300, height - 20));
        int left = (width - panelWidth) / 2;
        int top = (height - panelHeight) / 2;
        int buttonWidth = panelWidth - 36;
        int y = top + 60;
        int step = 30;
        addRenderableWidget(Button.builder(themeLabel(), button -> {
            BuildMateConfig.cycleTheme(); rebuildWidgets();
        }).bounds(left + 18, y, buttonWidth, 22).build()); y += step;
        addRenderableWidget(Button.builder(tipsLabel(), button -> {
            BuildMateConfig.toggleTips(); rebuildWidgets();
        }).bounds(left + 18, y, buttonWidth, 22).build()); y += step;
        addRenderableWidget(Button.builder(verificationLabel(), button -> {
            BuildMateConfig.toggleVerification(); rebuildWidgets();
        }).bounds(left + 18, y, buttonWidth, 22).build()); y += step;
        addRenderableWidget(Button.builder(onlyAvailableLabel(), button -> {
            BuildMateConfig.toggleOnlyAvailable(); rebuildWidgets();
        }).bounds(left + 18, y, buttonWidth, 22).build()); y += step;
        addRenderableWidget(Button.builder(Component.literal("Открыть папку чертежей"), button -> {
            BuildMateFiles.openFolder();
        }).bounds(left + 18, y, buttonWidth, 22).build()); y += step;
        addRenderableWidget(Button.builder(Component.literal("Открыть библиотеку BuildMate"), button -> {
            if (minecraft != null) minecraft.setScreenAndShow(new BuildMateScreen(this));
        }).bounds(left + 18, y, buttonWidth, 22).build()); y += step;
        addRenderableWidget(Button.builder(Component.literal("Готово"), button -> onClose())
                .bounds(width / 2 - 68, top + panelHeight - 28, 136, 20).build());
    }
    private Component themeLabel() {
        return Component.literal("Оформление: " + (BuildMateConfig.theme() == BuildMateConfig.Theme.CLASSIC
                ? "классическое" : "тёплый камень"));
    }
    private Component tipsLabel() {
        return Component.literal("Подсказки: " + (BuildMateConfig.tipsEnabled() ? "включены" : "выключены"));
    }
    private Component verificationLabel() {
        return Component.literal("Проверка постройки: " + (BuildMateConfig.verificationEnabled() ? "включена" : "выключена"));
    }
    private Component onlyAvailableLabel() {
        return Component.literal("Только доступные блоки: " + (BuildMateConfig.onlyAvailable() ? "включено" : "выключено"));
    }
    @Override
    public void extractRenderState(GuiGraphicsExtractor graphics) {
        int panelWidth = Math.min(420, Math.max(300, width - 24));
        int panelHeight = Math.min(340, Math.max(300, height - 20));
        int left = (width - panelWidth) / 2;
        int top = (height - panelHeight) / 2;
        graphics.fill(0, 0, width, height, BuildMateGui.dim());
        BuildMateGui.panel(graphics, left, top, panelWidth, panelHeight);
        BuildMateGui.accentLine(graphics, left + 1, top + 1, panelWidth - 2);
        BuildMateGui.logo(graphics, width / 2, top + 12, 2);
        graphics.centeredText(font, Component.literal("Настройки"), width / 2, top + 34, BuildMateGui.gold());
        graphics.centeredText(font, Component.literal(BuildMateGui.fit(font,
                "Клавиши: Minecraft → Настройки → Управление.", panelWidth - 40)),
                width / 2, top + panelHeight - 40, BuildMateGui.muted());
        super.extractRenderState(graphics);
    }
    @Override
    public void onClose() {
        if (minecraft != null) minecraft.setScreenAndShow(parent);
    }
}
'''
F["BuildMateHud.java"] = r'''
package ru.buildmate.client;
import net.fabricmc.fabric.api.client.rendering.v1.hud.HudElementRegistry;
import net.fabricmc.fabric.api.client.rendering.v1.hud.VanillaHudElements;
import net.minecraft.client.Minecraft;
import net.minecraft.client.gui.GuiGraphicsExtractor;
import net.minecraft.network.chat.Component;
import net.minecraft.resources.Identifier;
public final class BuildMateHud {
    private static final int PANEL_WIDTH = 250;
    private static long toastStartedAt;
    private static long toastEndsAt;
    private static String toastFileName = "";
    private BuildMateHud() { }
    public static void register() {
        HudElementRegistry.attachElementBefore(
                VanillaHudElements.CHAT,
                Identifier.fromNamespaceAndPath(BuildMateClient.MOD_ID, "hologram_hints"),
                BuildMateHud::extract
        );
    }
    public static void showPlacementHint(String fileName) {
        long now = System.currentTimeMillis();
        toastStartedAt = now;
        toastEndsAt = now + 5_000L;
        toastFileName = fileName == null ? "" : fileName;
    }
    private static void extract(GuiGraphicsExtractor graphics) {
        Minecraft client = Minecraft.getInstance();
        if (client.player == null || client.gui.screen() != null) return;
        int screenWidth = client.getWindow().getGuiScaledWidth();
        int screenHeight = client.getWindow().getGuiScaledHeight();
        long now = System.currentTimeMillis();
        if (BuildMateConfig.tipsEnabled() && BuildMateHologram.activeCount() > 0) {
            int width = Math.min(PANEL_WIDTH, Math.max(200, screenWidth - 16));
            int x = screenWidth - width - 8;
            int y = 8;
            int height = 104;
            BuildMateGui.panel(graphics, x, y, width, height);
            BuildMateGui.accentLine(graphics, x + 1, y + 1, width - 2);
            graphics.text(client.font, Component.literal("◆ BUILDMATE · " + BuildMateHologram.activeCount()),
                    x + 10, y + 6, BuildMateGui.gold());
            graphics.text(client.font, Component.literal(BuildMateGui.fit(client.font, BuildMateHologram.focusedFileName(), width - 20)),
                    x + 10, y + 19, BuildMateGui.text());
            graphics.text(client.font, Component.literal(BuildMateGui.fit(client.font, BuildMateClient.movementHint(), width - 20)),
                    x + 10, y + 33, BuildMateGui.muted());
            graphics.text(client.font, Component.literal(BuildMateGui.fit(client.font, BuildMateClient.heightRotationHint(), width - 20)),
                    x + 10, y + 46, BuildMateGui.muted());
            graphics.text(client.font, Component.literal(BuildMateGui.fit(client.font, BuildMateClient.layerOpacityHint(), width - 20)),
                    x + 10, y + 59, BuildMateGui.muted());
            graphics.text(client.font, Component.literal(BuildMateGui.fit(client.font, BuildMateClient.menuVisibilityHint(), width - 20)),
                    x + 10, y + 72, BuildMateGui.muted());
            if (BuildMateConfig.verificationEnabled() && BuildMateHologram.hasFocused()) {
                BuildMateHologram.Progress progress = BuildMateHologram.focusedProgress();
                int percent = Math.round(progress.fraction() * 100f);
                graphics.text(client.font, Component.literal("Построено: " + percent + "%"),
                        x + 10, y + 86, BuildMateGui.blue());
                BuildMateGui.progressBar(graphics, x + 80, y + 88, width - 92, 5, progress.fraction(), BuildMateGui.blue());
            }
        }
        if (now < toastEndsAt && toastEndsAt > toastStartedAt) {
            float elapsed = (now - toastStartedAt) / 260.0f;
            float slide = Math.min(1.0f, Math.max(0.0f, elapsed));
            slide = 1.0f - (float) Math.pow(1.0f - slide, 3.0);
            float fade = Math.min(1.0f, (toastEndsAt - now) / 550.0f);
            int alpha = Math.round(224 * fade);
            int cardWidth = Math.min(280, Math.max(200, screenWidth - 16));
            int cardHeight = 86;
            int targetX = screenWidth - cardWidth - 8;
            int x = targetX + Math.round((1.0f - slide) * (cardWidth + 18));
            int y = Math.max(110, screenHeight / 2 - cardHeight / 2);
            int bg = (alpha << 24) | (BuildMateGui.panel() & 0x00FFFFFF);
            int line = (Math.round(255 * fade) << 24) | (BuildMateGui.gold() & 0x00FFFFFF);
            int textColor = (Math.round(255 * fade) << 24) | (BuildMateGui.text() & 0x00FFFFFF);
            int mutedColor = (Math.round(225 * fade) << 24) | (BuildMateGui.muted() & 0x00FFFFFF);
            graphics.fill(x, y, x + cardWidth, y + cardHeight, bg);
            graphics.fill(x, y, x + cardWidth, y + 2, line);
            graphics.fill(x, y, x + 3, y + cardHeight, line);
            BuildMateIcons.draw(graphics, BuildMateIcons.BLUEPRINT, x + 10, y + 10, 2);
            graphics.text(client.font, Component.literal("Голограмма добавлена"), x + 48, y + 10, line);
            graphics.text(client.font, Component.literal(BuildMateGui.fit(client.font, toastFileName, cardWidth - 60)),
                    x + 48, y + 24, textColor);
            graphics.text(client.font, Component.literal(BuildMateGui.fit(client.font, BuildMateClient.openMenuHint(), cardWidth - 20)),
                    x + 10, y + 46, mutedColor);
            graphics.text(client.font, Component.literal(BuildMateGui.fit(client.font, BuildMateClient.movementHint(), cardWidth - 20)),
                    x + 10, y + 60, mutedColor);
            float remaining = Math.max(0f, (toastEndsAt - now) / 5000f);
            int trackY = y + cardHeight - 5;
            graphics.fill(x + 3, trackY, x + cardWidth - 3, trackY + 3, 0x66000000);
            int barWidth = Math.round((cardWidth - 6) * remaining);
            if (barWidth > 0) graphics.fill(x + 3, trackY, x + 3 + barWidth, trackY + 3, line);
        }
    }
}
'''
F["BuildMateClient.java"] = r'''
package ru.buildmate.client;
import com.mojang.blaze3d.platform.InputConstants;
import net.fabricmc.api.ClientModInitializer;
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
import net.fabricmc.fabric.api.client.keymapping.v1.KeyMappingContext;
import net.fabricmc.fabric.api.client.keymapping.v1.KeyMappingHelper;
import net.minecraft.client.KeyMapping;
import net.minecraft.client.Minecraft;
import net.minecraft.resources.Identifier;
import net.minecraft.world.phys.BlockHitResult;
public final class BuildMateClient implements ClientModInitializer {
    public static final String MOD_ID = "buildmate";
    private static final KeyMapping.Category CATEGORY = KeyMapping.Category.register(
            Identifier.fromNamespaceAndPath(MOD_ID, "main")
    );
    private static KeyMapping openMenu;
    private static KeyMapping toggleHologram;
    private static KeyMapping moveWest;
    private static KeyMapping moveEast;
    private static KeyMapping moveNorth;
    private static KeyMapping moveSouth;
    private static KeyMapping moveDown;
    private static KeyMapping moveUp;
    private static KeyMapping rotateLeft;
    private static KeyMapping rotateRight;
    private static KeyMapping layerDown;
    private static KeyMapping layerUp;
    private static KeyMapping opacityDown;
    private static KeyMapping opacityUp;
    private static boolean firstRunWindowOpened;
    private static int firstRunTicks;
    @Override
    public void onInitializeClient() {
        BuildMateConfig.load();
        BuildMateFiles.ensureFolders();
        openMenu = register("key.buildmate.open_menu", InputConstants.KEY_G);
        toggleHologram = register("key.buildmate.toggle_hologram", InputConstants.KEY_H);
        moveWest = register("key.buildmate.move_west", InputConstants.KEY_J);
        moveEast = register("key.buildmate.move_east", InputConstants.KEY_L);
        moveNorth = register("key.buildmate.move_north", InputConstants.KEY_I);
        moveSouth = register("key.buildmate.move_south", InputConstants.KEY_K);
        moveDown = register("key.buildmate.move_down", InputConstants.KEY_U);
        moveUp = register("key.buildmate.move_up", InputConstants.KEY_O);
        rotateLeft = register("key.buildmate.rotate_left", InputConstants.KEY_N);
        rotateRight = register("key.buildmate.rotate_right", InputConstants.KEY_M);
        layerDown = register("key.buildmate.layer_down", InputConstants.KEY_PAGEDOWN);
        layerUp = register("key.buildmate.layer_up", InputConstants.KEY_PAGEUP);
        opacityDown = register("key.buildmate.opacity_down", InputConstants.KEY_COMMA);
        opacityUp = register("key.buildmate.opacity_up", InputConstants.KEY_PERIOD);
        BuildMateWorldRenderer.register();
        BuildMateHud.register();
        ClientTickEvents.END_CLIENT_TICK.register(client -> {
            BuildMateHologram.handleWorldChange(client.level);
            if (!firstRunWindowOpened && !BuildMateConfig.welcomeCompleted() && client.player != null) {
                firstRunTicks++;
                if (firstRunTicks >= 40 && client.gui.screen() == null) {
                    firstRunWindowOpened = true;
                    client.setScreenAndShow(new BuildMateScreen());
                }
            }
            consume(openMenu, client, () -> client.setScreenAndShow(new BuildMateScreen()));
            consume(toggleHologram, client, BuildMateHologram::toggleFocusedVisibility);
            consume(moveWest, client, () -> BuildMateHologram.moveFocusedRelative(client.player, -1, 0));
            consume(moveEast, client, () -> BuildMateHologram.moveFocusedRelative(client.player, 1, 0));
            consume(moveNorth, client, () -> BuildMateHologram.moveFocusedRelative(client.player, 0, 1));
            consume(moveSouth, client, () -> BuildMateHologram.moveFocusedRelative(client.player, 0, -1));
            consume(moveDown, client, () -> BuildMateHologram.moveFocused(0, -1, 0));
            consume(moveUp, client, () -> BuildMateHologram.moveFocused(0, 1, 0));
            consume(rotateLeft, client, () -> BuildMateHologram.rotateFocused(-1));
            consume(rotateRight, client, () -> BuildMateHologram.rotateFocused(1));
            consume(layerDown, client, () -> BuildMateHologram.changeLayerFocused(-1));
            consume(layerUp, client, () -> BuildMateHologram.changeLayerFocused(1));
            consume(opacityDown, client, () -> BuildMateHologram.adjustOpacityFocused(-0.05f));
            consume(opacityUp, client, () -> BuildMateHologram.adjustOpacityFocused(0.05f));
            BuildMateHologram.tick(client.level, client.player);
            if (client.hitResult instanceof BlockHitResult blockHit) {
                BuildMateHologram.recheckAround(client.level, blockHit.getBlockPos());
            }
        });
    }
    private static KeyMapping register(String translationKey, int defaultKey) {
        return KeyMappingHelper.registerKeyMapping(
                new KeyMapping(translationKey, InputConstants.Type.KEYBOARD, defaultKey, CATEGORY),
                KeyMappingContext.IN_GAME
        );
    }
    private static void consume(KeyMapping mapping, Minecraft client, Runnable action) {
        while (mapping.consumeClick()) {
            if (client.player != null && client.gui.screen() == null) action.run();
        }
    }
    public static String keyLabel(KeyMapping mapping) {
        if (mapping == null || mapping.isUnbound()) return "—";
        return mapping.getTranslatedKeyMessage().getString();
    }
    public static String keyLabelOpen() { return keyLabel(openMenu); }
    public static String movementHint() {
        return "Движение: " + keyLabel(moveNorth) + "/" + keyLabel(moveSouth)
                + " · " + keyLabel(moveWest) + "/" + keyLabel(moveEast);
    }
    public static String heightRotationHint() {
        return "Высота: " + keyLabel(moveUp) + "/" + keyLabel(moveDown)
                + " · Поворот: " + keyLabel(rotateLeft) + "/" + keyLabel(rotateRight);
    }
    public static String layerOpacityHint() {
        return "Слои: " + keyLabel(layerUp) + "/" + keyLabel(layerDown)
                + " · Вид: " + keyLabel(opacityUp) + "/" + keyLabel(opacityDown);
    }
    public static String menuVisibilityHint() {
        return "Меню: " + keyLabel(openMenu) + " · Голограмма: " + keyLabel(toggleHologram);
    }
    public static String openMenuHint() {
        return "Меню BuildMate: " + keyLabel(openMenu);
    }
    public static void openMenu() {
        Minecraft.getInstance().setScreenAndShow(new BuildMateScreen());
    }
}
'''
for name, src in F.items():
    open(os.path.join(OUT, name), "w", encoding="utf-8").write(src.lstrip("\n"))
gp = "project/gradle.properties"
if os.path.exists(gp):
    t = open(gp, encoding="utf-8").read()
    t = re.sub(r"(?m)^mod_version=.*$", "mod_version=0.3.0", t)
    open(gp, "w", encoding="utf-8").write(t)
print("BuildMate 0.3.0: all 13 sources written, version set")
# ==================== ЧАСТЬ 3: глубина + быстрая стройка + превью + дизайн ====================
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
        g.fillGradient(x + 2, y + 2, x + w - 2, y + Math.max(3, Math.min(12, h / 3)), 0x10FFFFFF, 0x00FFFFFF);
        int d = dim();
        g.fill(x, y, x + 2, y + 1, d); g.fill(x, y, x + 1, y + 2, d);
        g.fill(x + w - 2, y, x + w, y + 1, d); g.fill(x + w - 1, y, x + w, y + 2, d);
        g.fill(x, y + h - 1, x + 2, y + h, d); g.fill(x, y + h - 2, x + 1, y + h, d);
        g.fill(x + w - 2, y + h - 1, x + w, y + h, d); g.fill(x + w - 1, y + h - 2, x + w, y + h, d);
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
F["BuildMateEasyPlace.java"] = r'''
package ru.buildmate.client;
import net.fabricmc.fabric.api.event.player.UseBlockCallback;
import net.minecraft.client.Minecraft;
import net.minecraft.core.BlockPos;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.InteractionResult;
import net.minecraft.world.entity.player.Inventory;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.level.Level;
import net.minecraft.world.inventory.ContainerInput;
import net.minecraft.world.phys.BlockHitResult;
public final class BuildMateEasyPlace {
    private static boolean enabled = true;
    private BuildMateEasyPlace() { }
    public static boolean isEnabled() { return enabled; }
    public static void toggle() { enabled = !enabled; }
    public static void register() {
        UseBlockCallback.EVENT.register(BuildMateEasyPlace::onUse);
    }
    private static InteractionResult onUse(Player player, Level level, InteractionHand hand, BlockHitResult hit) {
        if (!enabled) return InteractionResult.PASS;
        Minecraft mc = Minecraft.getInstance();
        if (mc.player == null || mc.gui.screen() != null) return InteractionResult.PASS;
        if (!BuildMateHologram.hasFocused()) return InteractionResult.PASS;
        BlockPos target = hit.getBlockPos().relative(hit.getDirection());
        if (!level.getBlockState(target).isAir()) return InteractionResult.PASS;
        String need = neededIdAt(target);
        if (need == null) return InteractionResult.PASS;
        return selectItem(mc, need) ? InteractionResult.PASS : InteractionResult.FAIL;
    }
    private static boolean selectItem(Minecraft mc, String need) {
        Inventory inv = mc.player.getInventory();
        ItemStack held = inv.getSelectedItem();
        if (!held.isEmpty() && idOf(held).equals(need)) return true;
        for (int i = 0; i < 9; i++) {
            ItemStack s = inv.getItem(i);
            if (!s.isEmpty() && idOf(s).equals(need)) { inv.setSelectedSlot(i); return true; }
        }
        int dest = inv.getSelectedSlot();
        for (int i = 9; i < 36; i++) {
            ItemStack s = inv.getItem(i);
            if (!s.isEmpty() && idOf(s).equals(need)) {
                try {
                    mc.gameMode.handleContainerInput(mc.player.inventoryMenu.containerId, i, dest, ContainerInput.SWAP, mc.player);
                    return true;
                } catch (Throwable t) {
                    return false;
                }
            }
        }
        return false;
    }
    private static String idOf(ItemStack stack) {
        return BuiltInRegistries.ITEM.getKey(stack.getItem()).toString();
    }
    private static String neededIdAt(BlockPos pos) {
        for (BuildMateHologram.Voxel v : BuildMateHologram.snapshot()) {
            if (v.x() == pos.getX() && v.y() == pos.getY() && v.z() == pos.getZ()) {
                String s = v.state();
                int b = s.indexOf('[');
                return b >= 0 ? s.substring(0, b) : s;
            }
        }
        return null;
    }
}
'''
F["BuildMatePreview.java"] = r'''
package ru.buildmate.client;
import net.minecraft.client.gui.Font;
import net.minecraft.client.gui.GuiGraphicsExtractor;
import net.minecraft.network.chat.Component;
import java.util.Arrays;
public final class BuildMatePreview {
    private static BuildMateSchematicReader.Blueprint cachedBp;
    private static float[] nx, ny, nz;
    private static int count;
    private BuildMatePreview() { }
    private static void build(BuildMateSchematicReader.Blueprint bp) {
        int total = bp.blocks().size();
        int stride = Math.max(1, total / 900);
        int cap = (total + stride - 1) / stride;
        nx = new float[cap]; ny = new float[cap]; nz = new float[cap];
        count = 0;
        var s = bp.summary();
        float maxExt = Math.max(1, Math.max(s.width(), Math.max(s.height(), s.length())));
        float cx = s.width() / 2f, cy = s.height() / 2f, cz = s.length() / 2f;
        for (int i = 0; i < total; i += stride) {
            var b = bp.blocks().get(i);
            nx[count] = (b.x() - cx) / maxExt;
            ny[count] = (b.y() - cy) / maxExt;
            nz[count] = (b.z() - cz) / maxExt;
            count++;
        }
    }
    public static void draw(GuiGraphicsExtractor g, Font font, int x, int y, int w, int h,
                            BuildMateSchematicReader.Blueprint bp) {
        BuildMateGui.inset(g, x, y, w, h);
        g.text(font, Component.literal("3D-превью"), x + 6, y + 4, BuildMateGui.gold());
        if (bp != cachedBp) { build(bp); cachedBp = bp; }
        if (count == 0) {
            g.centeredText(font, Component.literal("нет блоков"), x + w / 2, y + h / 2, BuildMateGui.muted());
            return;
        }
        double a = (System.currentTimeMillis() % 12000) / 12000.0 * Math.PI * 2;
        float ca = (float) Math.cos(a), sa = (float) Math.sin(a);
        float scale = Math.min(w, h) * 1.5f;
        long[] order = new long[count];
        float[] sx = new float[count], sy = new float[count];
        for (int i = 0; i < count; i++) {
            float rx = nx[i] * ca + nz[i] * sa;
            float rz = -nx[i] * sa + nz[i] * ca;
            sx[i] = x + w / 2f + rx * scale;
            sy[i] = y + h / 2f + (ny[i] * -0.85f + rz * 0.35f) * scale;
            int depthBits = Float.floatToRawIntBits(rz + 2f);
            order[i] = ((long) depthBits << 32) | (i & 0xFFFFFFFFL);
        }
        Arrays.sort(order);
        for (int k = 0; k < count; k++) {
            int i = (int) order[k];
            float t = k / (float) count;
            int r = Math.round(0x3E + (0x7E - 0x3E) * t);
            int gg = Math.round(0x6E + (0xC8 - 0x6E) * t);
            int b = Math.round(0x82 + (0xE3 - 0x82) * t);
            int col = 0xFF000000 | (r << 16) | (gg << 8) | b;
            int px = Math.round(sx[i]), py = Math.round(sy[i]);
            g.fill(px - 1, py - 1, px + 1, py + 1, col);
        }
    }
}
'''
F["BuildMateWorldRenderer.java"] = r'''
package ru.buildmate.client;
import java.util.ArrayList;
import java.util.HashSet;
import java.util.LinkedHashSet;
import java.util.List;
import java.util.Set;
import com.mojang.blaze3d.pipeline.RenderPipeline;
import com.mojang.blaze3d.systems.RenderSystem;
import com.mojang.blaze3d.vertex.DefaultVertexFormat;
import com.mojang.blaze3d.vertex.VertexConsumer;
import com.mojang.blaze3d.vertex.VertexFormat;
import com.mojang.renderpearl.api.buffers.GpuBufferSlice;
import com.mojang.renderpearl.api.commands.RenderPass;
import com.mojang.renderpearl.api.pipeline.BlendFunction;
import com.mojang.renderpearl.api.pipeline.ColorTargetState;
import com.mojang.renderpearl.api.pipeline.CompareOp;
import com.mojang.renderpearl.api.pipeline.DepthStencilState;
import com.mojang.renderpearl.api.pipeline.PrimitiveTopology;
import org.joml.Matrix4f;
import org.joml.Matrix4fc;
import org.joml.Vector3f;
import org.joml.Vector4f;
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientLifecycleEvents;
import net.fabricmc.fabric.api.client.rendering.v1.level.LevelExtractionEvents;
import net.fabricmc.fabric.api.client.rendering.v1.level.LevelRenderEvents;
import net.fabricmc.fabric.api.client.rendering.v1.level.LevelTerrainRenderContext;
import net.fabricmc.fabric.api.client.rendering.v1.level.LevelTranslucentRenderContext;
import net.minecraft.client.Minecraft;
import net.minecraft.client.renderer.BindGroupLayouts;
import net.minecraft.client.renderer.StagedVertexBuffer;
import net.minecraft.client.renderer.pipeline.RenderPipelines;
import net.minecraft.client.renderer.rendertype.RenderType;
import net.minecraft.client.renderer.texture.TextureAtlas;
import net.minecraft.client.renderer.texture.TextureResources;
import net.minecraft.resources.Identifier;
import net.minecraft.world.phys.Vec3;
public final class BuildMateWorldRenderer {
    private static final int MAX_RENDER_BLOCKS_PER_FRAME = 60_000;
    private static final int MAX_OVERLAYS_PER_FRAME = 20_000;
    private static final double MAX_RENDER_DISTANCE_SQUARED = 192.0 * 192.0;
    private static final float BLUE_R = 0.45f, BLUE_G = 0.72f, BLUE_B = 0.95f;
    private static final DepthStencilState DEPTH_READ = new DepthStencilState(CompareOp.LESS_THAN_OR_EQUAL, false);
    private static final RenderPipeline TEX_PIPELINE = RenderPipeline.builder(RenderPipelines.GLOBALS_SNIPPET)
            .withLocation(Identifier.fromNamespaceAndPath(BuildMateClient.MOD_ID, "pipeline/hologram_textured"))
            .withBindGroupLayout(BindGroupLayouts.PROJECTION)
            .withBindGroupLayout(BindGroupLayouts.DYNAMIC_TRANSFORMS)
            .withBindGroupLayout(BindGroupLayouts.SAMPLER0)
            .withFragmentShader("core/position_tex_color")
            .withCull(false)
            .withVertexShader("core/position_tex_color")
            .withVertexBinding(0, DefaultVertexFormat.POSITION_TEX_COLOR)
            .withPrimitiveTopology(PrimitiveTopology.QUADS)
            .withColorTargetState(new ColorTargetState(BlendFunction.TRANSLUCENT))
            .withDepthStencilState(DEPTH_READ)
            .build();
    private static final RenderPipeline COLOR_PIPELINE = RenderPipeline.builder(RenderPipelines.GLOBALS_SNIPPET)
            .withLocation(Identifier.fromNamespaceAndPath(BuildMateClient.MOD_ID, "pipeline/hologram"))
            .withBindGroupLayout(BindGroupLayouts.PROJECTION)
            .withBindGroupLayout(BindGroupLayouts.DYNAMIC_TRANSFORMS)
            .withFragmentShader("core/position_color")
            .withCull(false)
            .withVertexShader("core/position_color")
            .withVertexBinding(0, DefaultVertexFormat.POSITION_COLOR)
            .withPrimitiveTopology(PrimitiveTopology.QUADS)
            .withColorTargetState(new ColorTargetState(BlendFunction.TRANSLUCENT))
            .withDepthStencilState(DEPTH_READ)
            .build();
    private static final Vector4f COLOR_MODULATOR = new Vector4f(1f, 1f, 1f, 1f);
    private static final Vector3f MODEL_OFFSET = new Vector3f();
    private static final Matrix4f TEXTURE_MATRIX = new Matrix4f();
    private static final StagedVertexBuffer TEX_BUFFER =
            new StagedVertexBuffer(() -> "BuildMate Hologram Textured Buffer", RenderType.SMALL_BUFFER_SIZE * 16);
    private static final StagedVertexBuffer COLOR_BUFFER =
            new StagedVertexBuffer(() -> "BuildMate Hologram Color Buffer", RenderType.SMALL_BUFFER_SIZE * 4);
    private static List<BuildMateHologram.Voxel> extracted = List.of();
    private static List<BuildMateHologram.Overlay> extractedOverlays = List.of();
    private static List<BuildMateHologram.Voxel> occupancySource = List.of();
    private static Set<Long> occupiedAll = Set.of();
    private static StagedVertexBuffer.Draw texDraw;
    private static StagedVertexBuffer.Draw colorDraw;
    private static boolean registered;
    private static Identifier blockAtlasId;
    private static boolean atlasLookupFailed;
    private BuildMateWorldRenderer() { }
    public static void register() {
        if (registered) return;
        registered = true;
        LevelExtractionEvents.END_EXTRACTION.register(context -> {
            extracted = BuildMateHologram.snapshot();
            extractedOverlays = BuildMateHologram.overlaySnapshot();
            Set<String> states = new LinkedHashSet<>();
            for (BuildMateHologram.Voxel voxel : extracted) states.add(voxel.state());
            BuildMateBlockModels.warm(states);
        });
        LevelRenderEvents.BEFORE_RENDER_PASS.register(BuildMateWorldRenderer::prepare);
        LevelRenderEvents.AFTER_TRANSLUCENT_TERRAIN.register(BuildMateWorldRenderer::draw);
        LevelRenderEvents.AFTER_RENDER_PASS.register(ignored -> { TEX_BUFFER.endFrame(); COLOR_BUFFER.endFrame(); });
        ClientLifecycleEvents.CLIENT_STOPPING.register(client -> { TEX_BUFFER.close(); COLOR_BUFFER.close(); });
    }
    private static void prepare(LevelTerrainRenderContext context) {
        texDraw = null; colorDraw = null;
        List<BuildMateHologram.Voxel> source = extracted;
        if (source.isEmpty() && extractedOverlays.isEmpty()) return;
        if (source != occupancySource) {
            Set<Long> nextOccupied = new HashSet<>(Math.max(16, source.size() * 2));
            for (BuildMateHologram.Voxel voxel : source) nextOccupied.add(positionKey(voxel.x(), voxel.y(), voxel.z()));
            occupiedAll = nextOccupied; occupancySource = source;
        }
        Vec3 camera = context.levelState().cameraRenderState.pos;
        Matrix4f cameraMatrix = new Matrix4f();
        cameraMatrix.translate((float) -camera.x, (float) -camera.y, (float) -camera.z);
        List<BuildMateHologram.Voxel> visible = new ArrayList<>(Math.min(source.size(), MAX_RENDER_BLOCKS_PER_FRAME));
        for (BuildMateHologram.Voxel voxel : source) {
            double dx = voxel.x() + 0.5 - camera.x, dy = voxel.y() + 0.5 - camera.y, dz = voxel.z() + 0.5 - camera.z;
            if (dx * dx + dy * dy + dz * dz > MAX_RENDER_DISTANCE_SQUARED) continue;
            visible.add(voxel);
            if (visible.size() >= MAX_RENDER_BLOCKS_PER_FRAME) break;
        }
        boolean hasTex = false, hasColor = false;
        VertexConsumer texOut = null, colorOut = null;
        boolean useTex = blockAtlas() != null;
        for (BuildMateHologram.Voxel voxel : visible) {
            List<BuildMateBlockModels.Quad> quads = BuildMateBlockModels.quads(voxel.state());
            if (useTex && !quads.isEmpty()) {
                if (texOut == null) { texDraw = appendDraw(TEX_BUFFER, TEX_PIPELINE); texOut = TEX_BUFFER.getVertexBuilder(texDraw); }
                emitModel(texOut, cameraMatrix, voxel, quads); hasTex = true;
            } else {
                if (colorOut == null) { colorDraw = appendDraw(COLOR_BUFFER, COLOR_PIPELINE); colorOut = COLOR_BUFFER.getVertexBuilder(colorDraw); }
                emitCube(colorOut, cameraMatrix, voxel.x(), voxel.y(), voxel.z(), BLUE_R, BLUE_G, BLUE_B, voxel.alpha(), occupiedAll, true, 0f);
                hasColor = true;
            }
        }
        int overlayCount = 0;
        for (BuildMateHologram.Overlay overlay : extractedOverlays) {
            double dx = overlay.x() + 0.5 - camera.x, dy = overlay.y() + 0.5 - camera.y, dz = overlay.z() + 0.5 - camera.z;
            if (dx * dx + dy * dy + dz * dz > MAX_RENDER_DISTANCE_SQUARED) continue;
            if (colorOut == null) { colorDraw = appendDraw(COLOR_BUFFER, COLOR_PIPELINE); colorOut = COLOR_BUFFER.getVertexBuilder(colorDraw); }
            if (overlay.kind() == 0) emitCube(colorOut, cameraMatrix, overlay.x(), overlay.y(), overlay.z(), 0.92f, 0.30f, 0.26f, 0.5f, Set.of(), false, 0.004f);
            else emitCube(colorOut, cameraMatrix, overlay.x(), overlay.y(), overlay.z(), 0.66f, 0.44f, 0.90f, 0.5f, Set.of(), false, 0.004f);
            hasColor = true;
            if (++overlayCount >= MAX_OVERLAYS_PER_FRAME) break;
        }
        if (hasTex) TEX_BUFFER.upload();
        if (hasColor) COLOR_BUFFER.upload();
        if (!hasTex) texDraw = null;
        if (!hasColor) colorDraw = null;
    }
    private static StagedVertexBuffer.Draw appendDraw(StagedVertexBuffer buffer, RenderPipeline pipeline) {
        VertexFormat format = pipeline.getVertexFormatBinding(0);
        assert format != null;
        PrimitiveTopology topology = pipeline.getPrimitiveTopology();
        return buffer.appendDraw(format, topology,
                topology == PrimitiveTopology.QUADS ? RenderSystem.getProjectionType().vertexSorting() : null);
    }
    private static void emitModel(VertexConsumer out, Matrix4fc matrix, BuildMateHologram.Voxel voxel, List<BuildMateBlockModels.Quad> quads) {
        float x = voxel.x(), y = voxel.y(), z = voxel.z();
        for (BuildMateBlockModels.Quad quad : quads) {
            float shade = quad.shade();
            float r = BLUE_R * shade, g = BLUE_G * shade, b = BLUE_B * shade;
            float[] pos = quad.pos(); float[] uv = quad.uv();
            for (int i = 0; i < 4; i++) {
                out.addVertex(matrix, x + pos[i * 3], y + pos[i * 3 + 1], z + pos[i * 3 + 2])
                        .setColor(r, g, b, voxel.alpha()).setUv(uv[i * 2], uv[i * 2 + 1]);
            }
        }
    }
    private static void emitCube(VertexConsumer out, Matrix4fc matrix, int x, int y, int z,
                                 float r, float g, float b, float a, Set<Long> occupied, boolean cull, float pad) {
        float x0 = x - pad, y0 = y - pad, z0 = z - pad, x1 = x + 1 + pad, y1 = y + 1 + pad, z1 = z + 1 + pad;
        if (!cull || !occupied.contains(positionKey(x, y, z + 1))) quad(matrix, out, x0, y0, z1, x1, y0, z1, x1, y1, z1, x0, y1, z1, r * 0.82f, g * 0.82f, b * 0.82f, a);
        if (!cull || !occupied.contains(positionKey(x, y, z - 1))) quad(matrix, out, x1, y0, z0, x0, y0, z0, x0, y1, z0, x1, y1, z0, r * 0.82f, g * 0.82f, b * 0.82f, a);
        if (!cull || !occupied.contains(positionKey(x - 1, y, z))) quad(matrix, out, x0, y0, z0, x0, y0, z1, x0, y1, z1, x0, y1, z0, r * 0.68f, g * 0.68f, b * 0.68f, a);
        if (!cull || !occupied.contains(positionKey(x + 1, y, z))) quad(matrix, out, x1, y0, z1, x1, y0, z0, x1, y1, z0, x1, y1, z1, r * 0.68f, g * 0.68f, b * 0.68f, a);
        if (!cull || !occupied.contains(positionKey(x, y + 1, z))) quad(matrix, out, x0, y1, z1, x1, y1, z1, x1, y1, z0, x0, y1, z0, r, g, b, a);
        if (!cull || !occupied.contains(positionKey(x, y - 1, z))) quad(matrix, out, x0, y0, z0, x1, y0, z0, x1, y0, z1, x0, y0, z1, r * 0.55f, g * 0.55f, b * 0.55f, a);
    }
    private static void quad(Matrix4fc matrix, VertexConsumer out, float x1, float y1, float z1, float x2, float y2, float z2,
                             float x3, float y3, float z3, float x4, float y4, float z4, float r, float g, float b, float a) {
        out.addVertex(matrix, x1, y1, z1).setColor(r, g, b, a);
        out.addVertex(matrix, x2, y2, z2).setColor(r, g, b, a);
        out.addVertex(matrix, x3, y3, z3).setColor(r, g, b, a);
        out.addVertex(matrix, x4, y4, z4).setColor(r, g, b, a);
    }
    private static long positionKey(int x, int y, int z) {
        return (((long) x & 0x3FFFFFFL) << 38) | (((long) z & 0x3FFFFFFL) << 12) | ((long) y & 0xFFFL);
    }
    private static TextureResources blockAtlas() {
        var manager = Minecraft.getInstance().getAtlasManager();
        if (blockAtlasId == null && !atlasLookupFailed) {
            manager.forEach((id, atlas) -> {
                if (blockAtlasId != null) return;
                if (TextureAtlas.LOCATION_BLOCKS.equals(atlas.location())
                        || id.getPath().equals("blocks") || id.getPath().contains("atlas/blocks")) blockAtlasId = id;
            });
            if (blockAtlasId == null) atlasLookupFailed = true;
        }
        if (blockAtlasId == null) return null;
        try { return manager.getAtlasOrThrow(blockAtlasId).getTexture(); }
        catch (RuntimeException e) { blockAtlasId = null; atlasLookupFailed = false; return null; }
    }
    private static void draw(LevelTranslucentRenderContext context) {
        if (context.oitStage() != null) return;
        RenderPass renderPass = context.renderPass();
        if (texDraw != null) {
            StagedVertexBuffer.ExecuteInfo info = TEX_BUFFER.getExecuteInfo(texDraw);
            TextureResources atlas = blockAtlas();
            if (info != null && atlas != null) {
                renderPass.pushDebugGroup(() -> "BuildMate Hologram Textured");
                execute(renderPass, TEX_PIPELINE, info);
                renderPass.setUniform("Sampler0", atlas.textureView(), atlas.sampler());
                renderPass.drawIndexed(info.indexCount(), 1, info.firstIndex(), info.baseVertex(), 0);
                renderPass.popDebugGroup();
            }
        }
        if (colorDraw != null) {
            StagedVertexBuffer.ExecuteInfo info = COLOR_BUFFER.getExecuteInfo(colorDraw);
            if (info != null) {
                renderPass.pushDebugGroup(() -> "BuildMate Hologram Overlay");
                execute(renderPass, COLOR_PIPELINE, info);
                renderPass.drawIndexed(info.indexCount(), 1, info.firstIndex(), info.baseVertex(), 0);
                renderPass.popDebugGroup();
            }
        }
    }
    private static void execute(RenderPass renderPass, RenderPipeline pipeline, StagedVertexBuffer.ExecuteInfo info) {
        GpuBufferSlice dynamicTransforms = RenderSystem.getDynamicUniforms()
                .writeTransform(RenderSystem.getModelViewMatrixCopy(), COLOR_MODULATOR, MODEL_OFFSET, TEXTURE_MATRIX);
        renderPass.setPipeline(RenderSystem.getCompiledPipeline(pipeline, renderPass.activeSubpass()));
        RenderSystem.bindDefaultUniforms(renderPass);
        renderPass.setUniform("DynamicTransforms", dynamicTransforms);
        renderPass.setVertexBuffer(0, info.vertexBuffer().slice());
        renderPass.setIndexBuffer(info.indexBuffer(), info.indexType());
    }
}
'''
print("part3 core written")
for name, src in F.items():
    open(os.path.join(OUT, name), "w", encoding="utf-8").write(src.lstrip("\n"))
# ==================== ЧАСТЬ 3B: экраны (превью в библиотеке + тумблер быстрой стройки) ====================
F = {}
F["BuildMateClient.java"] = r'''
package ru.buildmate.client;
import com.mojang.blaze3d.platform.InputConstants;
import net.fabricmc.api.ClientModInitializer;
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
import net.fabricmc.fabric.api.client.keymapping.v1.KeyMappingContext;
import net.fabricmc.fabric.api.client.keymapping.v1.KeyMappingHelper;
import net.minecraft.client.KeyMapping;
import net.minecraft.client.Minecraft;
import net.minecraft.resources.Identifier;
import net.minecraft.world.phys.BlockHitResult;
public final class BuildMateClient implements ClientModInitializer {
    public static final String MOD_ID = "buildmate";
    private static final KeyMapping.Category CATEGORY = KeyMapping.Category.register(
            Identifier.fromNamespaceAndPath(MOD_ID, "main"));
    private static KeyMapping openMenu, toggleHologram, moveWest, moveEast, moveNorth, moveSouth,
            moveDown, moveUp, rotateLeft, rotateRight, layerDown, layerUp, opacityDown, opacityUp;
    private static boolean firstRunWindowOpened;
    private static int firstRunTicks;
    @Override
    public void onInitializeClient() {
        BuildMateConfig.load();
        BuildMateFiles.ensureFolders();
        openMenu = register("key.buildmate.open_menu", InputConstants.KEY_G);
        toggleHologram = register("key.buildmate.toggle_hologram", InputConstants.KEY_H);
        moveWest = register("key.buildmate.move_west", InputConstants.KEY_J);
        moveEast = register("key.buildmate.move_east", InputConstants.KEY_L);
        moveNorth = register("key.buildmate.move_north", InputConstants.KEY_I);
        moveSouth = register("key.buildmate.move_south", InputConstants.KEY_K);
        moveDown = register("key.buildmate.move_down", InputConstants.KEY_U);
        moveUp = register("key.buildmate.move_up", InputConstants.KEY_O);
        rotateLeft = register("key.buildmate.rotate_left", InputConstants.KEY_N);
        rotateRight = register("key.buildmate.rotate_right", InputConstants.KEY_M);
        layerDown = register("key.buildmate.layer_down", InputConstants.KEY_PAGEDOWN);
        layerUp = register("key.buildmate.layer_up", InputConstants.KEY_PAGEUP);
        opacityDown = register("key.buildmate.opacity_down", InputConstants.KEY_COMMA);
        opacityUp = register("key.buildmate.opacity_up", InputConstants.KEY_PERIOD);
        BuildMateWorldRenderer.register();
        BuildMateHud.register();
        BuildMateEasyPlace.register();
        ClientTickEvents.END_CLIENT_TICK.register(client -> {
            BuildMateHologram.handleWorldChange(client.level);
            if (!firstRunWindowOpened && !BuildMateConfig.welcomeCompleted() && client.player != null) {
                firstRunTicks++;
                if (firstRunTicks >= 40 && client.gui.screen() == null) {
                    firstRunWindowOpened = true;
                    client.setScreenAndShow(new BuildMateScreen());
                }
            }
            consume(openMenu, client, () -> client.setScreenAndShow(new BuildMateScreen()));
            consume(toggleHologram, client, BuildMateHologram::toggleFocusedVisibility);
            consume(moveWest, client, () -> BuildMateHologram.moveFocusedRelative(client.player, -1, 0));
            consume(moveEast, client, () -> BuildMateHologram.moveFocusedRelative(client.player, 1, 0));
            consume(moveNorth, client, () -> BuildMateHologram.moveFocusedRelative(client.player, 0, 1));
            consume(moveSouth, client, () -> BuildMateHologram.moveFocusedRelative(client.player, 0, -1));
            consume(moveDown, client, () -> BuildMateHologram.moveFocused(0, -1, 0));
            consume(moveUp, client, () -> BuildMateHologram.moveFocused(0, 1, 0));
            consume(rotateLeft, client, () -> BuildMateHologram.rotateFocused(-1));
            consume(rotateRight, client, () -> BuildMateHologram.rotateFocused(1));
            consume(layerDown, client, () -> BuildMateHologram.changeLayerFocused(-1));
            consume(layerUp, client, () -> BuildMateHologram.changeLayerFocused(1));
            consume(opacityDown, client, () -> BuildMateHologram.adjustOpacityFocused(-0.05f));
            consume(opacityUp, client, () -> BuildMateHologram.adjustOpacityFocused(0.05f));
            BuildMateHologram.tick(client.level, client.player);
            if (client.hitResult instanceof BlockHitResult blockHit) {
                BuildMateHologram.recheckAround(client.level, blockHit.getBlockPos());
            }
        });
    }
    private static KeyMapping register(String translationKey, int defaultKey) {
        return KeyMappingHelper.registerKeyMapping(
                new KeyMapping(translationKey, InputConstants.Type.KEYBOARD, defaultKey, CATEGORY),
                KeyMappingContext.IN_GAME);
    }
    private static void consume(KeyMapping mapping, Minecraft client, Runnable action) {
        while (mapping.consumeClick()) {
            if (client.player != null && client.gui.screen() == null) action.run();
        }
    }
    public static String keyLabel(KeyMapping mapping) {
        if (mapping == null || mapping.isUnbound()) return "—";
        return mapping.getTranslatedKeyMessage().getString();
    }
    public static String keyLabelOpen() { return keyLabel(openMenu); }
    public static String movementHint() {
        return "Движение: " + keyLabel(moveNorth) + "/" + keyLabel(moveSouth) + " · " + keyLabel(moveWest) + "/" + keyLabel(moveEast);
    }
    public static String heightRotationHint() {
        return "Высота: " + keyLabel(moveUp) + "/" + keyLabel(moveDown) + " · Поворот: " + keyLabel(rotateLeft) + "/" + keyLabel(rotateRight);
    }
    public static String layerOpacityHint() {
        return "Слои: " + keyLabel(layerUp) + "/" + keyLabel(layerDown) + " · Вид: " + keyLabel(opacityUp) + "/" + keyLabel(opacityDown);
    }
    public static String menuVisibilityHint() {
        return "Меню: " + keyLabel(openMenu) + " · Голограмма: " + keyLabel(toggleHologram);
    }
    public static String openMenuHint() { return "Меню BuildMate: " + keyLabel(openMenu); }
    public static void openMenu() { Minecraft.getInstance().setScreenAndShow(new BuildMateScreen()); }
}
'''
F["BuildMatePlacementScreen.java"] = r'''
package ru.buildmate.client;
import net.minecraft.client.gui.GuiGraphicsExtractor;
import net.minecraft.client.gui.components.Button;
import net.minecraft.client.gui.screens.Screen;
import net.minecraft.network.chat.Component;
public final class BuildMatePlacementScreen extends Screen {
    private final Screen parent;
    private String notice = "";
    public BuildMatePlacementScreen(Screen parent) {
        super(Component.literal("BuildMate — размещение"));
        this.parent = parent;
    }
    private int panelWidth() { return Math.min(460, Math.max(300, width - 20)); }
    private int panelHeight() { return Math.min(440, Math.max(300, height - 16)); }
    private int panelLeft() { return (width - panelWidth()) / 2; }
    private int panelTop() { return (height - panelHeight()) / 2; }
    @Override
    protected void init() {
        clearWidgets();
        int panelW = panelWidth(), panelH = panelHeight();
        int left = panelLeft(), top = panelTop();
        int inner = panelW - 32, gap = 8;
        int buttonWidth = (inner - gap) / 2;
        int rowStep = Math.max(18, Math.min(24, (panelH - 150) / 9));
        int buttonHeight = Math.min(20, rowStep);
        int y = top + 96;
        addRow(left, y, buttonWidth, gap, buttonHeight, "Вперёд", "Назад", () -> move(0, 1), () -> move(0, -1)); y += rowStep;
        addRow(left, y, buttonWidth, gap, buttonHeight, "Влево", "Вправо", () -> move(-1, 0), () -> move(1, 0)); y += rowStep;
        addRow(left, y, buttonWidth, gap, buttonHeight, "Выше", "Ниже",
                () -> BuildMateHologram.moveFocused(0, 1, 0), () -> BuildMateHologram.moveFocused(0, -1, 0)); y += rowStep;
        addRow(left, y, buttonWidth, gap, buttonHeight, "Поворот −90°", "Поворот +90°",
                () -> BuildMateHologram.rotateFocused(-1), () -> BuildMateHologram.rotateFocused(1)); y += rowStep;
        addRow(left, y, buttonWidth, gap, buttonHeight, "Слой −", "Слой +",
                () -> BuildMateHologram.changeLayerFocused(-1), () -> BuildMateHologram.changeLayerFocused(1)); y += rowStep;
        addRow(left, y, buttonWidth, gap, buttonHeight, "Прозрачнее", "Плотнее",
                () -> BuildMateHologram.adjustOpacityFocused(-0.05f), () -> BuildMateHologram.adjustOpacityFocused(0.05f)); y += rowStep;
        addRow(left, y, buttonWidth, gap, buttonHeight, "Сбросить", "Скрыть / показать",
                () -> {
                    if (BuildMateHologram.isFocusedLocked()) notice = "Сначала снимите закрепление";
                    else { if (minecraft != null) BuildMateHologram.resetFocusedPosition(minecraft.player); notice = "Размещение сброшено"; }
                }, BuildMateHologram::toggleFocusedVisibility); y += rowStep;
        addRow(left, y, buttonWidth, gap, buttonHeight,
                BuildMateHologram.isFocusedLocked() ? "Снять закрепление" : "Закрепить",
                BuildMateConfig.verificationEnabled() ? "Проверка: вкл." : "Проверка: выкл.",
                BuildMateHologram::toggleFocusedLock, BuildMateConfig::toggleVerification); y += rowStep;
        addRow(left, y, buttonWidth, gap, buttonHeight,
                BuildMateConfig.onlyAvailable() ? "Только доступные: вкл." : "Только доступные: выкл.",
                BuildMateEasyPlace.isEnabled() ? "Быстрая стройка: вкл." : "Быстрая стройка: выкл.",
                BuildMateConfig::toggleOnlyAvailable, BuildMateEasyPlace::toggle);
        addRenderableWidget(Button.builder(Component.literal("Готово"), button -> onClose())
                .bounds(width / 2 - 68, top + panelH - 28, 136, 20).build());
    }
    private void move(int strafe, int forward) {
        if (minecraft != null) BuildMateHologram.moveFocusedRelative(minecraft.player, strafe, forward);
    }
    private void addRow(int left, int y, int buttonWidth, int gap, int buttonHeight,
                        String leftLabel, String rightLabel, Runnable leftAction, Runnable rightAction) {
        addRenderableWidget(Button.builder(Component.literal(leftLabel), button -> {
            leftAction.run(); notice = leftLabel; rebuildWidgets();
        }).bounds(left + 16, y, buttonWidth, buttonHeight).build());
        addRenderableWidget(Button.builder(Component.literal(rightLabel), button -> {
            rightAction.run(); notice = rightLabel; rebuildWidgets();
        }).bounds(left + 16 + buttonWidth + gap, y, buttonWidth, buttonHeight).build());
    }
    @Override
    public void extractRenderState(GuiGraphicsExtractor graphics) {
        int panelW = panelWidth(), panelH = panelHeight();
        int left = panelLeft(), top = panelTop();
        graphics.fill(0, 0, width, height, BuildMateGui.dim());
        BuildMateGui.panel(graphics, left, top, panelW, panelH);
        BuildMateGui.accentLine(graphics, left + 1, top + 1, panelW - 2);
        graphics.centeredText(font, Component.literal("Настройки голограммы"), width / 2, top + 12, BuildMateGui.text());
        graphics.centeredText(font, Component.literal(BuildMateGui.fit(font, BuildMateHologram.focusedFileName(), panelW - 36)), width / 2, top + 26, BuildMateGui.muted());
        graphics.centeredText(font, Component.literal(BuildMateGui.fit(font, BuildMateHologram.focusedPlacementStatus(), panelW - 36)), width / 2, top + 40, BuildMateGui.gold());
        if (BuildMateConfig.verificationEnabled()) {
            BuildMateHologram.Progress progress = BuildMateHologram.focusedProgress();
            int percent = Math.round(progress.fraction() * 100f);
            graphics.centeredText(font, Component.literal("Построено: " + progress.correct() + "/" + progress.total() + " · " + percent + "%"), width / 2, top + 54, BuildMateGui.blue());
            BuildMateGui.progressBar(graphics, left + 24, top + 66, panelW - 48, 6, progress.fraction(), BuildMateGui.blue());
            graphics.centeredText(font, Component.literal("Не тот блок: " + progress.wrong() + " · Лишние: " + progress.extra()), width / 2, top + 76, BuildMateGui.muted());
        } else {
            graphics.centeredText(font, Component.literal("Проверка постройки выключена"), width / 2, top + 60, BuildMateGui.muted());
        }
        String helper = notice.isBlank() ? "Быстрая стройка: зажми ПКМ по грани рядом с голограммой." : notice;
        graphics.centeredText(font, Component.literal(BuildMateGui.fit(font, helper, panelW - 36)), width / 2, top + panelH - 40, notice.isBlank() ? BuildMateGui.muted() : BuildMateGui.gold());
        super.extractRenderState(graphics);
    }
    @Override
    public void onClose() { if (minecraft != null) minecraft.setScreenAndShow(parent); }
}
'''
print("part3B screens written")
for name, src in F.items():
    open(os.path.join(OUT, name), "w", encoding="utf-8").write(src.lstrip("\n"))
# ==================== ЧАСТЬ 3C: библиотека с вращающимся 3D-превью ====================
F = {}
F["BuildMateScreen.java"] = r'''
package ru.buildmate.client;
import net.minecraft.client.gui.GuiGraphicsExtractor;
import net.minecraft.client.gui.components.Button;
import net.minecraft.client.gui.screens.Screen;
import net.minecraft.client.input.MouseButtonEvent;
import net.minecraft.network.chat.Component;
import java.io.IOException;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.List;
public final class BuildMateScreen extends Screen {
    private enum View { HUB, LIBRARY }
    private record Tile(int x, int y, int w, int h, int icon, String label, Runnable action) { }
    private record Row(int x, int y, int w, int h, Path file) { }
    private final Screen parent;
    private List<Path> files = List.of();
    private Path selectedFile;
    private BuildMateSchematicReader.Summary selectedSummary;
    private BuildMateSchematicReader.Blueprint selectedBlueprint;
    private String parseError = "";
    private String notice = "";
    private View view = View.HUB;
    private int page;
    private double mouseX, mouseY;
    private final List<Tile> tiles = new ArrayList<>();
    private final List<Row> rows = new ArrayList<>();
    public BuildMateScreen() { this(null); }
    public BuildMateScreen(Screen parent) { super(Component.translatable("buildmate.title")); this.parent = parent; }
    private int panelWidth() { return Math.min(560, Math.max(300, width - 20)); }
    private int panelHeight() { return Math.min(460, Math.max(300, height - 20)); }
    private int panelLeft() { return (width - panelWidth()) / 2; }
    private int panelTop() { return (height - panelHeight()) / 2; }
    private int logoScale() { return panelWidth() >= 340 ? 3 : 2; }
    private boolean previewVisible() { return panelWidth() >= 470; }
    private int listWidth() { int inner = panelWidth() - 32; return previewVisible() ? (int) (inner * 0.56) : inner; }
    private int rowsPerPage() {
        int bottom = panelTop() + panelHeight();
        return Math.max(1, Math.min(8, (bottom - 192 - (panelTop() + 50)) / 26));
    }
    @Override
    protected void init() {
        files = BuildMateFiles.scan();
        clearWidgets(); tiles.clear(); rows.clear();
        int left = panelLeft(), top = panelTop(), panelW = panelWidth();
        int bottom = top + panelHeight();
        if (view == View.HUB) {
            int scale = logoScale();
            int tilesY = top + 16 + 7 * scale + 21;
            int gap = 8;
            int tileW = (panelW - 32 - gap * 2) / 3;
            int tileH = Math.max(54, Math.min(84, (panelHeight() - (tilesY - top) - 118) / 2));
            addTile(left + 16, tilesY, tileW, tileH, BuildMateIcons.BLUEPRINT, "Чертежи", () -> setView(View.LIBRARY));
            addTile(left + 16 + tileW + gap, tilesY, tileW, tileH, BuildMateIcons.SHULKER, "Материалы", this::openMaterials);
            addTile(left + 16 + (tileW + gap) * 2, tilesY, tileW, tileH, BuildMateIcons.MOVE, "Голограмма", this::openPlacement);
            int row2 = tilesY + tileH + gap;
            addTile(left + 16, row2, tileW, tileH, BuildMateIcons.GEAR, "Настройки",
                    () -> { if (minecraft != null) minecraft.setScreenAndShow(new BuildMateSettingsScreen(this)); });
            addTile(left + 16 + tileW + gap, row2, tileW, tileH, BuildMateIcons.FOLDER, "Папка", () -> {
                notice = BuildMateFiles.openFolder() ? "Открыта папка schematics рядом с mods"
                        : Component.translatable("buildmate.open_folder_error").getString();
            });
            addTile(left + 16 + (tileW + gap) * 2, row2, tileW, tileH, BuildMateIcons.REFRESH, "Обновить", () -> {
                files = BuildMateFiles.scan(); notice = "Библиотека обновлена"; rebuildWidgets();
            });
            addRenderableWidget(Button.builder(Component.translatable("buildmate.close"), button -> onClose())
                    .bounds(width / 2 - 68, bottom - 28, 136, 20).build());
        } else {
            int perPage = rowsPerPage();
            int pages = Math.max(1, (files.size() + perPage - 1) / perPage);
            page = Math.max(0, Math.min(page, pages - 1));
            int rowsY = top + 50;
            int lw = listWidth();
            int start = page * perPage, end = Math.min(files.size(), start + perPage);
            for (int i = start; i < end; i++) rows.add(new Row(left + 16, rowsY + (i - start) * 26, lw, 24, files.get(i)));
            int arrowY = bottom - 186;
            addRenderableWidget(Button.builder(Component.literal("◀"), button -> { page = Math.max(0, page - 1); rebuildWidgets(); })
                    .bounds(left + 16, arrowY, 30, 20).build());
            addRenderableWidget(Button.builder(Component.literal("▶"), button -> { page = Math.min(pages - 1, page + 1); rebuildWidgets(); })
                    .bounds(left + 16 + lw - 30, arrowY, 30, 20).build());
            int inner = panelW - 32, gap = 8, buttonW = (inner - gap) / 2;
            int row1 = bottom - 106;
            addRenderableWidget(Button.builder(Component.literal(selectedFile != null && BuildMateHologram.isActive(selectedFile)
                            ? "Скрыть выбранную" : "Показать выбранную"), button -> toggleSelectedHologram())
                    .bounds(left + 16, row1, buttonW, 20).build());
            addRenderableWidget(Button.builder(Component.literal("Настройки голограммы"), button -> openPlacement())
                    .bounds(left + 16 + buttonW + gap, row1, buttonW, 20).build());
            int row2 = bottom - 80;
            addRenderableWidget(Button.builder(Component.literal("Материалы и шалкеры"), button -> openMaterials())
                    .bounds(left + 16, row2, buttonW, 20).build());
            addRenderableWidget(Button.builder(Component.translatable("buildmate.refresh"), button -> {
                files = BuildMateFiles.scan(); notice = "Библиотека обновлена"; rebuildWidgets();
            }).bounds(left + 16 + buttonW + gap, row2, buttonW, 20).build());
            int row3 = bottom - 54;
            addRenderableWidget(Button.builder(Component.literal("← В меню"), button -> setView(View.HUB))
                    .bounds(left + 16, row3, buttonW, 20).build());
            addRenderableWidget(Button.builder(Component.translatable("buildmate.close"), button -> onClose())
                    .bounds(left + 16 + buttonW + gap, row3, buttonW, 20).build());
        }
    }
    private void addTile(int x, int y, int w, int h, int icon, String label, Runnable action) { tiles.add(new Tile(x, y, w, h, icon, label, action)); }
    private void setView(View next) { view = next; page = 0; rebuildWidgets(); }
    private void toggleSelectedHologram() {
        if (selectedFile == null) notice = "Сначала выбери чертёж";
        else {
            try {
                if (BuildMateHologram.isActive(selectedFile)) { BuildMateHologram.deactivate(selectedFile); notice = "Голограмма убрана"; }
                else if (minecraft != null && minecraft.player != null) {
                    BuildMateHologram.activate(selectedFile, minecraft.player, selectedBlueprint);
                    notice = "Голограмма добавлена";
                    BuildMateHud.showPlacementHint(selectedFile.getFileName().toString());
                } else notice = "Сначала войди в мир";
            } catch (IOException | RuntimeException e) {
                notice = "Ошибка чтения чертежа";
                parseError = e.getMessage() == null ? "Неизвестная ошибка" : e.getMessage();
            }
        }
        rebuildWidgets();
    }
    private void openPlacement() {
        if (selectedFile != null && BuildMateHologram.isActive(selectedFile)) BuildMateHologram.focus(selectedFile);
        if (!BuildMateHologram.hasFocused()) { notice = "Сначала покажи голограмму"; rebuildWidgets(); return; }
        if (minecraft != null) minecraft.setScreenAndShow(new BuildMatePlacementScreen(this));
    }
    private void openMaterials() {
        if (selectedFile == null || selectedSummary == null) { notice = "Сначала выбери чертёж"; rebuildWidgets(); return; }
        if (minecraft != null) minecraft.setScreenAndShow(new BuildMateMaterialsScreen(selectedFile, selectedSummary, this));
    }
    private void selectFile(Path file) {
        selectedFile = file; BuildMateHologram.focus(file);
        selectedSummary = null; selectedBlueprint = null; parseError = "";
        try { selectedBlueprint = BuildMateSchematicReader.readBlueprint(file); selectedSummary = selectedBlueprint.summary(); }
        catch (IOException | RuntimeException e) { parseError = e.getMessage() == null ? "Не удалось прочитать файл." : e.getMessage(); }
        rebuildWidgets();
    }
    @Override public void mouseMoved(double x, double y) { mouseX = x; mouseY = y; super.mouseMoved(x, y); }
    @Override public boolean mouseClicked(MouseButtonEvent event, boolean doubleClick) {
        if (event.isLeftMouse()) {
            for (Tile t : tiles) if (inside(t.x(), t.y(), t.w(), t.h(), event.x(), event.y())) { t.action().run(); return true; }
            for (Row r : rows) if (inside(r.x(), r.y(), r.w(), r.h(), event.x(), event.y())) { selectFile(r.file()); if (doubleClick) toggleSelectedHologram(); return true; }
        }
        return super.mouseClicked(event, doubleClick);
    }
    private static boolean inside(int x, int y, int w, int h, double mx, double my) { return mx >= x && mx < x + w && my >= y && my < y + h; }
    @Override
    public void extractRenderState(GuiGraphicsExtractor graphics) {
        int left = panelLeft(), top = panelTop(), panelW = panelWidth(), panelH = panelHeight();
        int bottom = top + panelH;
        graphics.fill(0, 0, width, height, BuildMateGui.dim());
        BuildMateGui.panel(graphics, left, top, panelW, panelH);
        BuildMateGui.accentLine(graphics, left + 1, top + 1, panelW - 2);
        if (view == View.HUB) drawHub(graphics, left, top, panelW, panelH, bottom);
        else drawLibrary(graphics, left, top, panelW, bottom);
        if (!notice.isBlank()) graphics.centeredText(font, Component.literal(BuildMateGui.fit(font, notice, panelW - 36)),
                width / 2, bottom - (view == View.HUB ? 44 : 116), BuildMateGui.gold());
        super.extractRenderState(graphics);
    }
    private void drawHub(GuiGraphicsExtractor graphics, int left, int top, int panelW, int panelH, int bottom) {
        int scale = logoScale();
        BuildMateGui.logo(graphics, width / 2, top + 16, scale);
        graphics.text(font, Component.literal("0.3.0"), width / 2 + BuildMateGui.logoWidth(scale) / 2 + 4, top + 16 + 7 * scale - 8, BuildMateGui.gold());
        graphics.centeredText(font, Component.translatable("buildmate.subtitle"), width / 2, top + 16 + 7 * scale + 6, BuildMateGui.muted());
        long now = System.currentTimeMillis();
        for (Tile tile : tiles) {
            boolean hover = inside(tile.x(), tile.y(), tile.w(), tile.h(), mouseX, mouseY);
            BuildMateGui.inset(graphics, tile.x(), tile.y(), tile.w(), tile.h());
            if (hover) { graphics.fill(tile.x() + 1, tile.y() + 1, tile.x() + tile.w() - 1, tile.y() + tile.h() - 1, 0x1AFFFFFF);
                graphics.outline(tile.x(), tile.y(), tile.w(), tile.h(), BuildMateGui.gold()); }
            int bob = hover ? (int) Math.round(Math.sin(now / 170.0) * 1.5) : 0;
            int ix = tile.x() + (tile.w() - 32) / 2;
            int iy = tile.y() + Math.max(6, (tile.h() - 32 - 14) / 2) - bob;
            BuildMateIcons.draw(graphics, tile.icon(), ix, iy, 2);
            graphics.centeredText(font, Component.literal(tile.label()), tile.x() + tile.w() / 2, tile.y() + tile.h() - 13,
                    hover ? BuildMateGui.text() : BuildMateGui.muted());
        }
        int statusY = top + 16 + 7 * scale + 21 + 2 * Math.max(54, Math.min(84, (panelH - (16 + 7 * scale + 21) - 118) / 2)) + 8 + 6;
        int statusH = Math.max(30, bottom - 52 - statusY);
        BuildMateGui.inset(graphics, left + 16, statusY, panelW - 32, statusH);
        graphics.text(font, Component.literal("Схем: " + files.size() + "   ·   В мире: " + BuildMateHologram.activeCount()), left + 24, statusY + 6, BuildMateGui.text());
        String second = selectedSummary != null ? "Выбрано: " + selectedSummary.name()
                : (files.isEmpty() ? "Добавь .litematic или .schem в папку schematics и нажми «Обновить»" : "Открой «Чертежи», чтобы выбрать постройку");
        graphics.text(font, Component.literal(BuildMateGui.fit(font, second, panelW - 52)), left + 24, statusY + 19, BuildMateGui.muted());
        if (BuildMateHologram.hasFocused() && BuildMateConfig.verificationEnabled() && statusH >= 44) {
            BuildMateHologram.Progress p = BuildMateHologram.focusedProgress();
            graphics.text(font, Component.literal("Построено: " + p.correct() + "/" + p.total() + " · " + Math.round(p.fraction() * 100f) + "%"), left + 24, statusY + 32, BuildMateGui.blue());
            BuildMateGui.progressBar(graphics, left + 24, statusY + 44, panelW - 52, 6, p.fraction(), BuildMateGui.blue());
        } else if (!BuildMateConfig.welcomeCompleted() && statusH >= 44) {
            graphics.text(font, Component.literal(BuildMateGui.fit(font, "Подсказка: клавиша " + BuildMateClient.keyLabelOpen() + " открывает это меню.", panelW - 52)), left + 24, statusY + 32, BuildMateGui.goldDim());
        }
    }
    private void drawLibrary(GuiGraphicsExtractor graphics, int left, int top, int panelW, int bottom) {
        graphics.centeredText(font, Component.translatable("buildmate.library"), width / 2, top + 14, BuildMateGui.gold());
        graphics.centeredText(font, Component.literal("Чертежей: " + files.size() + "   ·   В мире: " + BuildMateHologram.activeCount()), width / 2, top + 30, BuildMateGui.muted());
        int lw = listWidth();
        if (rows.isEmpty()) {
            BuildMateGui.inset(graphics, left + 16, top + 50, lw, 70);
            graphics.centeredText(font, Component.translatable("buildmate.empty"), left + 16 + lw / 2, top + 66, BuildMateGui.text());
            graphics.centeredText(font, Component.translatable("buildmate.empty_hint_short"), left + 16 + lw / 2, top + 82, BuildMateGui.muted());
        }
        for (Row row : rows) {
            boolean hover = inside(row.x(), row.y(), row.w(), row.h(), mouseX, mouseY);
            boolean selected = row.file().equals(selectedFile);
            boolean active = BuildMateHologram.isActive(row.file());
            BuildMateGui.inset(graphics, row.x(), row.y(), row.w(), row.h());
            if (hover) graphics.fill(row.x() + 1, row.y() + 1, row.x() + row.w() - 1, row.y() + row.h() - 1, 0x1AFFFFFF);
            if (selected) graphics.outline(row.x(), row.y(), row.w(), row.h(), BuildMateGui.gold());
            BuildMateIcons.draw(graphics, active ? BuildMateIcons.EYE : BuildMateIcons.BLUEPRINT, row.x() + 5, row.y() + 4, 1);
            graphics.text(font, Component.literal(BuildMateGui.fit(font, row.file().getFileName().toString(), row.w() - 60)),
                    row.x() + 26, row.y() + 8, selected ? BuildMateGui.text() : BuildMateGui.muted());
            if (active) graphics.text(font, Component.literal("◆"), row.x() + row.w() - 16, row.y() + 8, BuildMateGui.gold());
        }
        if (previewVisible()) {
            int px = left + 16 + lw + 8;
            int pw = panelW - 32 - lw - 8;
            int py = top + 50;
            int ph = bottom - 192 - py;
            if (selectedBlueprint != null) BuildMatePreview.draw(graphics, font, px, py, pw, ph, selectedBlueprint);
            else { BuildMateGui.inset(graphics, px, py, pw, ph);
                graphics.centeredText(font, Component.literal("Выбери чертёж —"), px + pw / 2, py + ph / 2 - 8, BuildMateGui.muted());
                graphics.centeredText(font, Component.literal("здесь появится 3D-превью"), px + pw / 2, py + ph / 2 + 4, BuildMateGui.muted()); }
        }
        int perPage = rowsPerPage();
        int pages = Math.max(1, (files.size() + perPage - 1) / perPage);
        graphics.centeredText(font, Component.literal("Страница " + (page + 1) + "/" + pages), left + 16 + lw / 2, bottom - 180, BuildMateGui.muted());
        int detailY = bottom - 164;
        BuildMateGui.inset(graphics, left + 16, detailY, panelW - 32, 52);
        if (selectedSummary != null) {
            graphics.fill(left + 16, detailY, left + 19, detailY + 52, BuildMateGui.gold());
            graphics.text(font, Component.literal(BuildMateGui.fit(font, "Выбрано: " + selectedSummary.name(), panelW - 56)), left + 26, detailY + 6, BuildMateGui.text());
            graphics.text(font, Component.literal("Размер: " + selectedSummary.width() + " × " + selectedSummary.height() + " × " + selectedSummary.length()), left + 26, detailY + 20, BuildMateGui.muted());
            graphics.text(font, Component.literal("Блоков: " + selectedSummary.blockCount() + "  ·  Материалов: " + selectedSummary.materials().size()), left + 26, detailY + 34, BuildMateGui.blue());
        } else if (selectedFile != null && !parseError.isBlank()) {
            graphics.fill(left + 16, detailY, left + 19, detailY + 52, BuildMateGui.red());
            graphics.text(font, Component.literal("Не удалось прочитать чертёж"), left + 26, detailY + 6, BuildMateGui.red());
            graphics.textWithWordWrap(font, Component.literal(BuildMateGui.fit(font, parseError, 220)), left + 26, detailY + 20, panelW - 56, BuildMateGui.muted());
        } else {
            graphics.text(font, Component.literal(BuildMateGui.fit(font, "Один клик — выбрать, двойной — показать голограмму.", panelW - 56)), left + 26, detailY + 20, BuildMateGui.muted());
        }
    }
    @Override public void onClose() { BuildMateConfig.completeWelcome(); if (minecraft != null) minecraft.setScreenAndShow(parent); }
}
'''
for name, src in F.items():
    open(os.path.join(OUT, name), "w", encoding="utf-8").write(src.lstrip("\n"))
print("BuildMate 0.3.0 part3 complete: depth occlusion + easy place + rotating preview + glass design")
# ==================== ЧАСТЬ 4: исправление глубины + честная быстрая постройка + заметный дизайн ====================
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
    public static int panel()      { return warm() ? 0xE6201A14 : 0xE6171A20; }
    public static int panelInner() { return warm() ? 0xD02A221A : 0xD01F242C; }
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
    private static void roundCorners(GuiGraphicsExtractor g, int x, int y, int w, int h, int cut, int col) {
        g.fill(x, y, x + cut, y + 1, col); g.fill(x, y, x + 1, y + cut, col);
        g.fill(x + w - cut, y, x + w, y + 1, col); g.fill(x + w - 1, y, x + w, y + cut, col);
        g.fill(x, y + h - 1, x + cut, y + h, col); g.fill(x, y + h - cut, x + 1, y + h, col);
        g.fill(x + w - cut, y + h - 1, x + w, y + h, col); g.fill(x + w - 1, y + h - cut, x + w, y + h, col);
    }
    public static void panel(GuiGraphicsExtractor g, int x, int y, int w, int h) {
        g.fill(x, y, x + w, y + h, bevelDark());
        g.fill(x + 1, y + 1, x + w - 1, y + h - 1, panel());
        g.fill(x + 1, y + 1, x + w - 1, y + 2, bevelLight());
        g.fill(x + 1, y + 1, x + 2, y + h - 1, bevelLight());
        g.fillGradient(x + 2, y + 2, x + w - 2, y + Math.max(4, Math.min(16, h / 3)), 0x2AFFFFFF, 0x00FFFFFF);
        roundCorners(g, x, y, w, h, 3, dim());
    }
    public static void inset(GuiGraphicsExtractor g, int x, int y, int w, int h) {
        g.fill(x, y, x + w, y + h, bevelDark());
        g.fill(x + 1, y + 1, x + w - 1, y + h - 1, panelInner());
        g.fill(x + 1, y + h - 2, x + w - 1, y + h - 1, bevelLight());
        g.fill(x + w - 2, y + 1, x + w - 1, y + h - 1, bevelLight());
        g.fillGradient(x + 2, y + 2, x + w - 2, y + Math.max(3, Math.min(10, h / 3)), 0x1EFFFFFF, 0x00FFFFFF);
        roundCorners(g, x, y, w, h, 2, panel());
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
        if (fill > 0) { g.fill(x + 1, y + 1, x + 1 + fill, y + h - 1, color); g.fill(x + 1, y + 1, x + 1 + fill, y + 2, 0x55FFFFFF); }
    }
    public static String fit(Font font, String s, int maxWidth) {
        if (s == null) return "";
        if (font.width(s) <= maxWidth) return s;
        int ellW = font.width("…");
        StringBuilder b = new StringBuilder();
        for (int i = 0; i < s.length(); i++) { if (font.width(b.toString() + s.charAt(i)) + ellW > maxWidth) break; b.append(s.charAt(i)); }
        return b + "…";
    }
    private static final String[] GLYPHS = {
        "11110 10001 10001 11110 10001 10001 11110","10001 10001 10001 10001 10001 10001 01110",
        "11111 00100 00100 00100 00100 00100 11111","10000 10000 10000 10000 10000 10000 11111",
        "11110 10001 10001 10001 10001 10001 11110","10001 11011 10101 10101 10001 10001 10001",
        "01110 10001 10001 11111 10001 10001 10001","11111 00100 00100 00100 00100 00100 00100",
        "11111 10000 10000 11110 10000 10000 11111"};
    public static int logoWidth(int scale) { return 9 * (5 * scale + scale) - scale; }
    public static void logo(GuiGraphicsExtractor g, int centerX, int y, int scale) {
        int x0 = centerX - logoWidth(scale) / 2;
        for (int pass = 0; pass < 2; pass++) for (int li = 0; li < 9; li++) {
            String[] rows = GLYPHS[li].split(" ");
            int lx = x0 + li * (5 * scale + scale);
            for (int ry = 0; ry < 7; ry++) for (int rx = 0; rx < 5; rx++) {
                if (rows[ry].charAt(rx) != '1') continue;
                int px = lx + rx * scale, py = y + ry * scale;
                if (pass == 0) g.fill(px + scale, py + scale, px + 2 * scale, py + 2 * scale, 0xFF0A0C10);
                else {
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
'''
F["BuildMateEasyPlace.java"] = r'''
package ru.buildmate.client;
import net.fabricmc.fabric.api.event.player.UseBlockCallback;
import net.minecraft.client.Minecraft;
import net.minecraft.core.BlockPos;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.InteractionResult;
import net.minecraft.world.entity.player.Inventory;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.level.Level;
import net.minecraft.world.inventory.ContainerInput;
import net.minecraft.world.phys.BlockHitResult;
public final class BuildMateEasyPlace {
    private static boolean enabled = false;
    private BuildMateEasyPlace() { }
    public static boolean isEnabled() { return enabled; }
    public static void toggle() { enabled = !enabled; }
    public static void register() { UseBlockCallback.EVENT.register(BuildMateEasyPlace::onUse); }
    private static InteractionResult onUse(Player player, Level level, InteractionHand hand, BlockHitResult hit) {
        if (!enabled) return InteractionResult.PASS;
        Minecraft mc = Minecraft.getInstance();
        if (mc.player == null || mc.gui.screen() != null) return InteractionResult.PASS;
        if (!BuildMateHologram.hasFocused()) return InteractionResult.PASS;
        BlockPos target = hit.getBlockPos().relative(hit.getDirection());
        String need = BuildMateHologram.focusedExpectedIdAt(target.getX(), target.getY(), target.getZ());
        boolean inside = BuildMateHologram.focusedContains(target.getX(), target.getY(), target.getZ());
        if (need == null) {
            // Inside the hologram area but nothing should be here -> place nothing.
            if (inside) return InteractionResult.FAIL;
            return InteractionResult.PASS;
        }
        if (!level.getBlockState(target).isAir()) return InteractionResult.PASS;
        return selectItem(mc, need) ? InteractionResult.PASS : InteractionResult.FAIL;
    }
    private static boolean selectItem(Minecraft mc, String need) {
        Inventory inv = mc.player.getInventory();
        ItemStack held = inv.getSelectedItem();
        if (!held.isEmpty() && idOf(held).equals(need)) return true;
        for (int i = 0; i < 9; i++) {
            ItemStack s = inv.getItem(i);
            if (!s.isEmpty() && idOf(s).equals(need)) { inv.setSelectedSlot(i); return true; }
        }
        int dest = inv.getSelectedSlot();
        for (int i = 9; i < 36; i++) {
            ItemStack s = inv.getItem(i);
            if (!s.isEmpty() && idOf(s).equals(need)) {
                try { mc.gameMode.handleContainerInput(mc.player.inventoryMenu.containerId, i, dest, ContainerInput.SWAP, mc.player); return true; }
                catch (Throwable t) { return false; }
            }
        }
        return false;
    }
    private static String idOf(ItemStack stack) { return BuiltInRegistries.ITEM.getKey(stack.getItem()).toString(); }
}
'''
print("part4 A written")
for name, src in F.items():
    open(os.path.join(OUT, name), "w", encoding="utf-8").write(src.lstrip("\n"))
# ==================== ЧАСТЬ 4C ====================
F = {}
F["BuildMateHologram.java"] = r'''
package ru.buildmate.client;
import net.minecraft.core.BlockPos;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.level.Level;
import net.minecraft.world.level.block.state.BlockState;
import java.io.IOException;
import java.nio.file.Path;
import java.util.ArrayList;
import java.util.HashMap;
import java.util.HashSet;
import java.util.LinkedHashMap;
import java.util.List;
import java.util.Map;
import java.util.Set;
import java.util.TreeMap;
public final class BuildMateHologram {
    private static final Map<Path, Instance> ACTIVE = new LinkedHashMap<>();
    private static Path focused;
    private static List<Voxel> cachedSnapshot = List.of();
    private static List<Overlay> cachedOverlays = List.of();
    private static boolean dirty = true;
    private static Object worldIdentity;
    private static Map<String, Long> availability = Map.of();
    private static int availabilityTicker;
    private static final int SWEEP_BUDGET_PER_TICK = 6000;
    private static final int MAX_VERIFY_VOLUME = 4_000_000;
    private BuildMateHologram() { }
    public record Voxel(int x, int y, int z, String state, float alpha) { }
    public record Overlay(int x, int y, int z, int kind) { }
    public record Progress(int correct, int total, int wrong, int extra) {
        public float fraction() { return total <= 0 ? 0f : (float) correct / (float) total; }
    }
    private record Transformed(int x, int y, int z, String id, String state) { }
    private static final class Instance {
        final Path file; final BuildMateSchematicReader.Blueprint blueprint;
        int x, y, z, rotation; int layer = -1; float opacity = 0.45f; boolean visible = true; boolean locked;
        boolean transformDirty = true; List<Transformed> transformed = List.of();
        int minX, minY, minZ, sizeX, sizeY, sizeZ;
        Map<Long, String> expected = Map.of(); byte[] status = new byte[0]; int sweepIndex; boolean verifyReady;
        int correct, wrong, extra; final Set<Long> wrongKeys = new HashSet<>(); final Set<Long> extraKeys = new HashSet<>();
        Instance(Path file, BuildMateSchematicReader.Blueprint bp, Player player) {
            this.file = file; this.blueprint = bp;
            double yaw = Math.toRadians(player.getYRot());
            this.x = player.getBlockX() + (int) Math.round(-Math.sin(yaw) * 4.0);
            this.y = player.getBlockY();
            this.z = player.getBlockZ() + (int) Math.round(Math.cos(yaw) * 4.0);
        }
    }
    public static void handleWorldChange(Object w) { if (worldIdentity == w) return; ACTIVE.clear(); focused = null; worldIdentity = w; BuildMateBlockModels.clear(); invalidate(); }
    public static void activate(Path f, Player p) throws IOException { activate(f, p, null); }
    public static void activate(Path f, Player p, BuildMateSchematicReader.Blueprint prepared) throws IOException {
        Path key = f.toAbsolutePath().normalize();
        Instance ex = ACTIVE.get(key);
        if (ex == null) { var bp = prepared != null ? prepared : BuildMateSchematicReader.readBlueprint(f); ex = new Instance(key, bp, p); ACTIVE.put(key, ex); }
        focused = key; invalidate();
    }
    public static void deactivate(Path f) { if (f == null) return; Path k = f.toAbsolutePath().normalize(); ACTIVE.remove(k); if (k.equals(focused)) focused = ACTIVE.isEmpty() ? null : ACTIVE.keySet().stream().reduce((a,b)->b).orElse(null); invalidate(); }
    public static boolean isActive(Path f) { return f != null && ACTIVE.containsKey(f.toAbsolutePath().normalize()); }
    public static void focus(Path f) { if (f == null) return; Path k = f.toAbsolutePath().normalize(); if (ACTIVE.containsKey(k)) focused = k; }
    public static int activeCount() { return ACTIVE.size(); }
    public static boolean hasFocused() { return focused() != null; }
    public static float focusedOpacity() { Instance i = focused(); return i == null ? 0.45f : i.opacity; }
    public static int focusedLayer() { Instance i = focused(); return i == null ? -1 : i.layer; }
    public static int focusedHeight() { Instance i = focused(); return i == null ? 0 : i.blueprint.summary().height(); }
    public static String focusedPlacementStatus() { Instance i = focused(); return i == null ? "Нет выбранной голограммы" : status(i.file); }
    public static String status(Path f) {
        if (f == null) return "Не выбрана";
        Instance i = ACTIVE.get(f.toAbsolutePath().normalize());
        if (i == null) return "Не отображается";
        String lt = i.layer < 0 ? "все слои" : "слой " + (i.layer + 1) + "/" + i.blueprint.summary().height();
        return (i.visible ? "показана" : "скрыта") + (i.locked ? ", закреплена" : ", свободна") + ", " + lt + ", поворот " + (i.rotation * 90) + "°, прозрачность " + Math.round((1f - i.opacity) * 100) + "%";
    }
    public static void toggleFocusedVisibility() { Instance i = focused(); if (i == null) return; i.visible = !i.visible; invalidate(); }
    public static boolean isFocusedLocked() { Instance i = focused(); return i != null && i.locked; }
    public static void toggleFocusedLock() { Instance i = focused(); if (i == null) return; i.locked = !i.locked; invalidate(); }
    public static void rotateFocused(int d) { Instance i = focused(); if (i == null || i.locked) return; i.rotation = Math.floorMod(i.rotation + d, 4); i.transformDirty = true; invalidateVerification(); invalidate(); }
    public static void moveFocused(int dx, int dy, int dz) { Instance i = focused(); if (i == null || i.locked) return; i.x += dx; i.y += dy; i.z += dz; i.transformDirty = true; invalidateVerification(); invalidate(); }
    public static void moveFocusedRelative(Player p, int strafe, int forward) {
        Instance i = focused(); if (i == null || i.locked || p == null) return;
        double yaw = Math.toRadians(p.getYRot());
        i.x += (int) Math.round(-strafe * Math.cos(yaw) - forward * Math.sin(yaw));
        i.z += (int) Math.round(-strafe * Math.sin(yaw) + forward * Math.cos(yaw));
        i.transformDirty = true; invalidateVerification(); invalidate();
    }
    public static void changeLayerFocused(int d) {
        Instance i = focused(); if (i == null) return;
        int h = Math.max(1, i.blueprint.summary().height());
        if (d > 0) { if (i.layer < 0) i.layer = 0; else if (i.layer >= h - 1) i.layer = -1; else i.layer++; }
        else { if (i.layer < 0) i.layer = h - 1; else if (i.layer <= 0) i.layer = -1; else i.layer--; }
        invalidate();
    }
    public static void adjustOpacityFocused(float d) { Instance i = focused(); if (i == null) return; i.opacity = Math.max(0.06f, Math.min(0.85f, i.opacity + d)); invalidate(); }
    public static void resetFocusedPosition(Player p) {
        Instance i = focused(); if (i == null || i.locked || p == null) return;
        double yaw = Math.toRadians(p.getYRot());
        i.x = p.getBlockX() + (int) Math.round(-Math.sin(yaw) * 4.0); i.y = p.getBlockY(); i.z = p.getBlockZ() + (int) Math.round(Math.cos(yaw) * 4.0);
        i.rotation = 0; i.layer = -1; i.transformDirty = true; invalidateVerification(); invalidate();
    }
    public static String focusedFileName() { Instance i = focused(); return i == null ? "" : i.file.getFileName().toString(); }
    private static Instance focused() { return focused == null ? null : ACTIVE.get(focused); }
    public static void invalidate() { dirty = true; }
    public static void invalidateVerification() { for (Instance i : ACTIVE.values()) { i.verifyReady = false; i.sweepIndex = 0; i.correct = 0; i.wrong = 0; i.extra = 0; i.wrongKeys.clear(); i.extraKeys.clear(); i.status = new byte[0]; } invalidate(); }
    public static String focusedExpectedIdAt(int x, int y, int z) { Instance i = focused(); if (i == null) return null; ensureTransformed(i); return i.expected.get(positionKey(x, y, z)); }
    public static boolean focusedContains(int x, int y, int z) {
        Instance i = focused(); if (i == null) return false; ensureTransformed(i);
        return x >= i.minX && x < i.minX + i.sizeX && y >= i.minY && y < i.minY + i.sizeY && z >= i.minZ && z < i.minZ + i.sizeZ;
    }
    private static void ensureTransformed(Instance i) {
        if (!i.transformDirty) return;
        var s = i.blueprint.summary();
        List<Transformed> list = new ArrayList<>(i.blueprint.blocks().size());
        Map<Long, String> expected = new HashMap<>();
        int minX = Integer.MAX_VALUE, minY = Integer.MAX_VALUE, minZ = Integer.MAX_VALUE;
        int maxX = Integer.MIN_VALUE, maxY = Integer.MIN_VALUE, maxZ = Integer.MIN_VALUE;
        for (var b : i.blueprint.blocks()) {
            int rx, rz;
            switch (i.rotation) {
                case 1 -> { rx = s.length() - 1 - b.z(); rz = b.x(); }
                case 2 -> { rx = s.width() - 1 - b.x(); rz = s.length() - 1 - b.z(); }
                case 3 -> { rx = b.z(); rz = s.width() - 1 - b.x(); }
                default -> { rx = b.x(); rz = b.z(); }
            }
            int wx = i.x + rx, wy = i.y + b.y(), wz = i.z + rz;
            list.add(new Transformed(wx, wy, wz, b.id(), b.state()));
            expected.put(positionKey(wx, wy, wz), b.id());
            minX = Math.min(minX, wx); minY = Math.min(minY, wy); minZ = Math.min(minZ, wz);
            maxX = Math.max(maxX, wx); maxY = Math.max(maxY, wy); maxZ = Math.max(maxZ, wz);
        }
        i.transformed = list; i.expected = expected;
        if (list.isEmpty()) { i.minX = i.minY = i.minZ = 0; i.sizeX = i.sizeY = i.sizeZ = 0; }
        else { i.minX = minX; i.minY = minY; i.minZ = minZ; i.sizeX = maxX - minX + 1; i.sizeY = maxY - minY + 1; i.sizeZ = maxZ - minZ + 1; }
        i.transformDirty = false; i.verifyReady = false;
    }
    public static List<Voxel> snapshot() {
        if (!dirty) return cachedSnapshot;
        List<Voxel> result = new ArrayList<>(); List<Overlay> overlays = new ArrayList<>();
        boolean verification = BuildMateConfig.verificationEnabled();
        boolean onlyAvailable = BuildMateConfig.onlyAvailable();
        for (Instance i : ACTIVE.values()) {
            if (!i.visible) continue;
            ensureTransformed(i);
            int minL = i.layer < 0 ? 0 : i.layer, maxL = i.layer < 0 ? i.blueprint.summary().height() - 1 : i.layer;
            Map<String, Long> used = onlyAvailable ? new HashMap<>() : Map.of();
            for (Transformed t : i.transformed) {
                int ly = t.y() - i.y; if (ly < minL || ly > maxL) continue;
                if (verification && i.verifyReady) { int idx = indexOf(i, t.x(), t.y(), t.z()); if (idx >= 0 && idx < i.status.length) { byte st = i.status[idx]; if (st == 1 || st == 3) continue; } }
                if (onlyAvailable) { long have = availability.getOrDefault(t.id(), 0L); long spent = used.getOrDefault(t.id(), 0L); if (have - spent <= 0) continue; used.merge(t.id(), 1L, Long::sum); }
                result.add(new Voxel(t.x(), t.y(), t.z(), t.state(), i.opacity));
            }
            if (verification && i.verifyReady) {
                for (long k : i.wrongKeys) { int[] xyz = decodeKey(k); int ly = xyz[1] - i.y; if (ly < minL || ly > maxL) continue; overlays.add(new Overlay(xyz[0], xyz[1], xyz[2], 0)); }
                for (long k : i.extraKeys) { int[] xyz = decodeKey(k); int ly = xyz[1] - i.y; if (ly < minL || ly > maxL) continue; overlays.add(new Overlay(xyz[0], xyz[1], xyz[2], 1)); }
            }
        }
        cachedSnapshot = List.copyOf(result); cachedOverlays = List.copyOf(overlays); dirty = false;
        return cachedSnapshot;
    }
    public static List<Overlay> overlaySnapshot() { snapshot(); return cachedOverlays; }
    public static Progress focusedProgress() { Instance i = focused(); if (i == null) return new Progress(0,0,0,0); ensureTransformed(i); return new Progress(i.correct, i.expected.size(), i.wrong, i.extra); }
    public static void tick(Level level, Player player) {
        if (level == null) return;
        if (BuildMateConfig.onlyAvailable() && player != null) {
            availabilityTicker++;
            if (availabilityTicker >= 20 || availability.isEmpty()) {
                availabilityTicker = 0;
                var snap = BuildMateInventoryScanner.scan(player);
                Map<String, Long> merged = new TreeMap<>(snap.directItems());
                snap.shulkerItems().forEach((id, c) -> merged.merge(id, c, Long::sum));
                availability = Map.copyOf(merged); invalidate();
            }
        }
        if (!BuildMateConfig.verificationEnabled()) return;
        int budget = SWEEP_BUDGET_PER_TICK; boolean changed = false;
        for (Instance i : ACTIVE.values()) {
            if (!i.visible) continue;
            ensureTransformed(i);
            long vol = (long) i.sizeX * i.sizeY * i.sizeZ;
            if (vol <= 0 || vol > MAX_VERIFY_VOLUME) continue;
            if (!i.verifyReady) { i.status = new byte[(int) vol]; i.sweepIndex = 0; i.correct = 0; i.wrong = 0; i.extra = 0; i.wrongKeys.clear(); i.extraKeys.clear(); i.verifyReady = true; }
            int total = i.status.length; int n = Math.min(budget, total - i.sweepIndex);
            for (int k = 0; k < n; k++) { changed |= classify(i, i.sweepIndex, level); i.sweepIndex++; }
            budget -= n; if (i.sweepIndex >= total) i.sweepIndex = 0; if (budget <= 0) break;
        }
        if (changed) invalidate();
    }
    public static void recheckAround(Level level, BlockPos c) {
        if (level == null || c == null || !BuildMateConfig.verificationEnabled()) return;
        boolean changed = false;
        for (Instance i : ACTIVE.values()) {
            if (!i.visible || !i.verifyReady) continue;
            for (int dx = -2; dx <= 2; dx++) for (int dy = -2; dy <= 2; dy++) for (int dz = -2; dz <= 2; dz++) {
                int idx = indexOf(i, c.getX() + dx, c.getY() + dy, c.getZ() + dz);
                if (idx >= 0 && idx < i.status.length) changed |= classify(i, idx, level);
            }
        }
        if (changed) invalidate();
    }
    private static boolean classify(Instance i, int idx, Level level) {
        int x = i.minX + idx % i.sizeX; int rem = idx / i.sizeX; int z = i.minZ + rem % i.sizeZ; int y = i.minY + rem / i.sizeZ;
        long key = positionKey(x, y, z);
        String expected = i.expected.get(key);
        BlockState world = level.getBlockState(new BlockPos(x, y, z));
        boolean air = world.isAir();
        byte next;
        if (expected == null) next = air ? (byte) 0 : (byte) 4;
        else if (air) next = (byte) 2;
        else next = BuiltInRegistries.BLOCK.getKey(world.getBlock()).toString().equals(expected) ? (byte) 1 : (byte) 3;
        byte prev = i.status[idx];
        if (prev == next) return false;
        i.status[idx] = next;
        if (prev == 1) i.correct--; else if (prev == 3) { i.wrong--; i.wrongKeys.remove(key); } else if (prev == 4) { i.extra--; i.extraKeys.remove(key); }
        if (next == 1) i.correct++; else if (next == 3) { i.wrong++; i.wrongKeys.add(key); } else if (next == 4) { i.extra++; i.extraKeys.add(key); }
        return true;
    }
    private static int indexOf(Instance i, int x, int y, int z) {
        int dx = x - i.minX, dy = y - i.minY, dz = z - i.minZ;
        if (dx < 0 || dy < 0 || dz < 0 || dx >= i.sizeX || dy >= i.sizeY || dz >= i.sizeZ) return -1;
        return (dy * i.sizeZ + dz) * i.sizeX + dx;
    }
    private static long positionKey(int x, int y, int z) { return (((long)x & 0x3FFFFFFL) << 38) | (((long)z & 0x3FFFFFFL) << 12) | ((long)y & 0xFFFL); }
    private static int[] decodeKey(long key) {
        int x = (int) (key >> 38); int z = (int) ((key >> 12) & 0x3FFFFFFL); int y = (int) (key & 0xFFFL);
        if ((x & 0x2000000) != 0) x |= 0xFC000000; if ((z & 0x2000000) != 0) z |= 0xFC000000; if ((y & 0x800) != 0) y |= 0xFFFFF000;
        return new int[]{x, y, z};
    }
}
'''
F["BuildMateSettingsScreen.java"] = r'''
package ru.buildmate.client;
import net.minecraft.client.gui.GuiGraphicsExtractor;
import net.minecraft.client.gui.components.Button;
import net.minecraft.client.gui.screens.Screen;
import net.minecraft.network.chat.Component;
public final class BuildMateSettingsScreen extends Screen {
    private final Screen parent;
    public BuildMateSettingsScreen(Screen parent) { super(Component.literal("BuildMate — настройки")); this.parent = parent; }
    @Override protected void init() {
        clearWidgets();
        int pw = Math.min(420, Math.max(300, width - 24));
        int ph = Math.min(380, Math.max(320, height - 20));
        int left = (width - pw) / 2, top = (height - ph) / 2;
        int bw = pw - 36; int y = top + 56; int step = 30;
        addRenderableWidget(Button.builder(Component.literal("Оформление: " + (BuildMateConfig.theme() == BuildMateConfig.Theme.CLASSIC ? "классическое" : "тёплый камень")), b -> { BuildMateConfig.cycleTheme(); rebuildWidgets(); }).bounds(left + 18, y, bw, 22).build()); y += step;
        addRenderableWidget(Button.builder(Component.literal("Подсказки: " + (BuildMateConfig.tipsEnabled() ? "включены" : "выключены")), b -> { BuildMateConfig.toggleTips(); rebuildWidgets(); }).bounds(left + 18, y, bw, 22).build()); y += step;
        addRenderableWidget(Button.builder(Component.literal("Проверка постройки: " + (BuildMateConfig.verificationEnabled() ? "включена" : "выключена")), b -> { BuildMateConfig.toggleVerification(); rebuildWidgets(); }).bounds(left + 18, y, bw, 22).build()); y += step;
        addRenderableWidget(Button.builder(Component.literal("Только доступные блоки: " + (BuildMateConfig.onlyAvailable() ? "включено" : "выключено")), b -> { BuildMateConfig.toggleOnlyAvailable(); rebuildWidgets(); }).bounds(left + 18, y, bw, 22).build()); y += step;
        addRenderableWidget(Button.builder(Component.literal("Быстрая постройка: " + (BuildMateEasyPlace.isEnabled() ? "включена" : "выключена")), b -> { BuildMateEasyPlace.toggle(); rebuildWidgets(); }).bounds(left + 18, y, bw, 22).build()); y += step;
        addRenderableWidget(Button.builder(Component.literal("Открыть папку чертежей"), b -> BuildMateFiles.openFolder()).bounds(left + 18, y, bw, 22).build()); y += step;
        addRenderableWidget(Button.builder(Component.literal("Открыть библиотеку BuildMate"), b -> { if (minecraft != null) minecraft.setScreenAndShow(new BuildMateScreen(this)); }).bounds(left + 18, y, bw, 22).build());
        addRenderableWidget(Button.builder(Component.literal("Готово"), b -> onClose()).bounds(width / 2 - 68, top + ph - 28, 136, 20).build());
    }
    @Override public void extractRenderState(GuiGraphicsExtractor graphics) {
        int pw = Math.min(420, Math.max(300, width - 24));
        int ph = Math.min(380, Math.max(320, height - 20));
        int left = (width - pw) / 2, top = (height - ph) / 2;
        graphics.fill(0, 0, width, height, BuildMateGui.dim());
        BuildMateGui.panel(graphics, left, top, pw, ph);
        BuildMateGui.accentLine(graphics, left + 1, top + 1, pw - 2);
        BuildMateGui.logo(graphics, width / 2, top + 12, 2);
        graphics.centeredText(font, Component.literal("Настройки"), width / 2, top + 34, BuildMateGui.gold());
        graphics.centeredText(font, Component.literal(BuildMateGui.fit(font, "Быстрая постройка: зажми ПКМ по грани рядом с голограммой — мод сам возьмёт нужный блок.", pw - 40)), width / 2, top + ph - 40, BuildMateGui.muted());
        super.extractRenderState(graphics);
    }
    @Override public void onClose() { if (minecraft != null) minecraft.setScreenAndShow(parent); }
}
'''
F["BuildMatePlacementScreen.java"] = r'''
package ru.buildmate.client;
import net.minecraft.client.gui.GuiGraphicsExtractor;
import net.minecraft.client.gui.components.Button;
import net.minecraft.client.gui.screens.Screen;
import net.minecraft.network.chat.Component;
public final class BuildMatePlacementScreen extends Screen {
    private final Screen parent; private String notice = "";
    public BuildMatePlacementScreen(Screen parent) { super(Component.literal("BuildMate — размещение")); this.parent = parent; }
    private int panelWidth() { return Math.min(460, Math.max(300, width - 20)); }
    private int panelHeight() { return Math.min(440, Math.max(300, height - 16)); }
    private int panelLeft() { return (width - panelWidth()) / 2; }
    private int panelTop() { return (height - panelHeight()) / 2; }
    @Override protected void init() {
        clearWidgets();
        int pw = panelWidth(), ph = panelHeight(), left = panelLeft(), top = panelTop();
        int inner = pw - 32, gap = 8, bw = (inner - gap) / 2;
        int rowStep = Math.max(18, Math.min(24, (ph - 150) / 9)); int bh = Math.min(20, rowStep); int y = top + 96;
        addRow(left, y, bw, gap, bh, "Вперёд", "Назад", () -> move(0, 1), () -> move(0, -1)); y += rowStep;
        addRow(left, y, bw, gap, bh, "Влево", "Вправо", () -> move(-1, 0), () -> move(1, 0)); y += rowStep;
        addRow(left, y, bw, gap, bh, "Выше", "Ниже", () -> BuildMateHologram.moveFocused(0, 1, 0), () -> BuildMateHologram.moveFocused(0, -1, 0)); y += rowStep;
        addRow(left, y, bw, gap, bh, "Поворот −90°", "Поворот +90°", () -> BuildMateHologram.rotateFocused(-1), () -> BuildMateHologram.rotateFocused(1)); y += rowStep;
        addRow(left, y, bw, gap, bh, "Слой −", "Слой +", () -> BuildMateHologram.changeLayerFocused(-1), () -> BuildMateHologram.changeLayerFocused(1)); y += rowStep;
        addRow(left, y, bw, gap, bh, "Прозрачнее", "Плотнее", () -> BuildMateHologram.adjustOpacityFocused(-0.05f), () -> BuildMateHologram.adjustOpacityFocused(0.05f)); y += rowStep;
        addRow(left, y, bw, gap, bh, "Сбросить", "Скрыть / показать", () -> { if (BuildMateHologram.isFocusedLocked()) notice = "Сначала снимите закрепление"; else { if (minecraft != null) BuildMateHologram.resetFocusedPosition(minecraft.player); notice = "Размещение сброшено"; } }, BuildMateHologram::toggleFocusedVisibility); y += rowStep;
        addRow(left, y, bw, gap, bh, BuildMateHologram.isFocusedLocked() ? "Снять закрепление" : "Закрепить", BuildMateConfig.verificationEnabled() ? "Проверка: вкл." : "Проверка: выкл.", BuildMateHologram::toggleFocusedLock, BuildMateConfig::toggleVerification); y += rowStep;
        addRow(left, y, bw, gap, bh, BuildMateConfig.onlyAvailable() ? "Только доступные: вкл." : "Только доступные: выкл.", BuildMateEasyPlace.isEnabled() ? "Быстрая постройка: вкл." : "Быстрая постройка: выкл.", BuildMateConfig::toggleOnlyAvailable, BuildMateEasyPlace::toggle);
        addRenderableWidget(Button.builder(Component.literal("Готово"), b -> onClose()).bounds(width / 2 - 68, top + ph - 28, 136, 20).build());
    }
    private void move(int s, int f) { if (minecraft != null) BuildMateHologram.moveFocusedRelative(minecraft.player, s, f); }
    private void addRow(int left, int y, int bw, int gap, int bh, String ll, String rl, Runnable la, Runnable ra) {
        addRenderableWidget(Button.builder(Component.literal(ll), b -> { la.run(); notice = ll; rebuildWidgets(); }).bounds(left + 16, y, bw, bh).build());
        addRenderableWidget(Button.builder(Component.literal(rl), b -> { ra.run(); notice = rl; rebuildWidgets(); }).bounds(left + 16 + bw + gap, y, bw, bh).build());
    }
    @Override public void extractRenderState(GuiGraphicsExtractor graphics) {
        int pw = panelWidth(), ph = panelHeight(), left = panelLeft(), top = panelTop();
        graphics.fill(0, 0, width, height, BuildMateGui.dim());
        BuildMateGui.panel(graphics, left, top, pw, ph);
        BuildMateGui.accentLine(graphics, left + 1, top + 1, pw - 2);
        graphics.centeredText(font, Component.literal("Настройки голограммы"), width / 2, top + 12, BuildMateGui.text());
        graphics.centeredText(font, Component.literal(BuildMateGui.fit(font, BuildMateHologram.focusedFileName(), pw - 36)), width / 2, top + 26, BuildMateGui.muted());
        graphics.centeredText(font, Component.literal(BuildMateGui.fit(font, BuildMateHologram.focusedPlacementStatus(), pw - 36)), width / 2, top + 40, BuildMateGui.gold());
        if (BuildMateConfig.verificationEnabled()) {
            var p = BuildMateHologram.focusedProgress();
            graphics.centeredText(font, Component.literal("Построено: " + p.correct() + "/" + p.total() + " · " + Math.round(p.fraction() * 100f) + "%"), width / 2, top + 54, BuildMateGui.blue());
            BuildMateGui.progressBar(graphics, left + 24, top + 66, pw - 48, 6, p.fraction(), BuildMateGui.blue());
            graphics.centeredText(font, Component.literal("Не тот блок: " + p.wrong() + " · Лишние: " + p.extra()), width / 2, top + 76, BuildMateGui.muted());
        } else graphics.centeredText(font, Component.literal("Проверка постройки выключена"), width / 2, top + 60, BuildMateGui.muted());
        String helper = notice.isBlank() ? "Быстрая постройка: зажми ПКМ по грани рядом с голограммой." : notice;
        graphics.centeredText(font, Component.literal(BuildMateGui.fit(font, helper, pw - 36)), width / 2, top + ph - 40, notice.isBlank() ? BuildMateGui.muted() : BuildMateGui.gold());
        super.extractRenderState(graphics);
    }
    @Override public void onClose() { if (minecraft != null) minecraft.setScreenAndShow(parent); }
}
'''
for name, src in F.items():
    open(os.path.join(OUT, name), "w", encoding="utf-8").write(src.lstrip("\n"))
print("BuildMate part4 complete: correct depth, honest fast-build (default OFF), visible rounded glass design")
# ==================== ЧАСТЬ 5: стабильная голограмма + тумблер глубины + быстрая постройка по воздуху + клавиша + скругление ====================
F = {}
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
    private static boolean occlusion = false;
    private static boolean fastBuildOnlyInside = true;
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
            occlusion = Boolean.parseBoolean(p.getProperty("occlusion", "false"));
            fastBuildOnlyInside = Boolean.parseBoolean(p.getProperty("fastBuildOnlyInside", "true"));
        } catch (IOException e) { System.err.println("[BuildMate] load: " + e.getMessage()); }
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
            p.setProperty("occlusion", Boolean.toString(occlusion));
            p.setProperty("fastBuildOnlyInside", Boolean.toString(fastBuildOnlyInside));
            try (OutputStream out = Files.newOutputStream(FILE)) { p.store(out, "BuildMate settings"); }
        } catch (IOException e) { System.err.println("[BuildMate] save: " + e.getMessage()); }
    }
    public static Theme theme() { return theme; }
    public static boolean tipsEnabled() { return tipsEnabled; }
    public static boolean welcomeCompleted() { return welcomeCompleted; }
    public static boolean verificationEnabled() { return verificationEnabled; }
    public static boolean onlyAvailable() { return onlyAvailable; }
    public static boolean occlusion() { return occlusion; }
    public static boolean fastBuildOnlyInside() { return fastBuildOnlyInside; }
    public static void completeWelcome() { welcomeCompleted = true; save(); }
    public static void cycleTheme() { theme = theme == Theme.CLASSIC ? Theme.WARM_STONE : Theme.CLASSIC; save(); }
    public static void toggleTips() { tipsEnabled = !tipsEnabled; save(); }
    public static void toggleVerification() { verificationEnabled = !verificationEnabled; save(); BuildMateHologram.invalidateVerification(); }
    public static void toggleOnlyAvailable() { onlyAvailable = !onlyAvailable; save(); BuildMateHologram.invalidate(); }
    public static void toggleOcclusion() { occlusion = !occlusion; save(); BuildMateWorldRenderer.refreshDepth(); }
    public static void toggleFastBuildOnlyInside() { fastBuildOnlyInside = !fastBuildOnlyInside; save(); }
}
'''
F["BuildMateGui.java"] = r'''
package ru.buildmate.client;
import net.minecraft.client.gui.Font;
import net.minecraft.client.gui.GuiGraphicsExtractor;
import net.minecraft.network.chat.Component;
public final class BuildMateGui {
    private BuildMateGui() { }
    public static boolean warm() { return BuildMateConfig.theme() == BuildMateConfig.Theme.WARM_STONE; }
    public static int dim()        { return 0xB00A0C10; }
    public static int panel()      { return warm() ? 0xE6201A14 : 0xE6171A20; }
    public static int panelInner() { return warm() ? 0xD02A221A : 0xD01F242C; }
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
    private static void roundCorners(GuiGraphicsExtractor g, int x, int y, int w, int h, int cut, int col) {
        g.fill(x, y, x + cut, y + 1, col); g.fill(x, y, x + 1, y + cut, col);
        g.fill(x + w - cut, y, x + w, y + 1, col); g.fill(x + w - 1, y, x + w, y + cut, col);
        g.fill(x, y + h - 1, x + cut, y + h, col); g.fill(x, y + h - cut, x + 1, y + h, col);
        g.fill(x + w - cut, y + h - 1, x + w, y + h, col); g.fill(x + w - 1, y + h - cut, x + w, y + h, col);
    }
    public static void panel(GuiGraphicsExtractor g, int x, int y, int w, int h) {
        g.fill(x, y, x + w, y + h, bevelDark());
        g.fill(x + 1, y + 1, x + w - 1, y + h - 1, panel());
        g.fill(x + 1, y + 1, x + w - 1, y + 2, bevelLight());
        g.fill(x + 1, y + 1, x + 2, y + h - 1, bevelLight());
        g.fillGradient(x + 2, y + 2, x + w - 2, y + Math.max(4, Math.min(16, h / 3)), 0x2AFFFFFF, 0x00FFFFFF);
        roundCorners(g, x, y, w, h, 3, dim());
    }
    public static void inset(GuiGraphicsExtractor g, int x, int y, int w, int h) {
        g.fill(x, y, x + w, y + h, bevelDark());
        g.fill(x + 1, y + 1, x + w - 1, y + h - 1, panelInner());
        g.fill(x + 1, y + h - 2, x + w - 1, y + h - 1, bevelLight());
        g.fill(x + w - 2, y + 1, x + w - 1, y + h - 1, bevelLight());
        g.fillGradient(x + 2, y + 2, x + w - 2, y + Math.max(3, Math.min(10, h / 3)), 0x1EFFFFFF, 0x00FFFFFF);
        roundCorners(g, x, y, w, h, 2, panel());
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
        if (fill > 0) { g.fill(x + 1, y + 1, x + 1 + fill, y + h - 1, color); g.fill(x + 1, y + 1, x + 1 + fill, y + 2, 0x55FFFFFF); }
    }
    public static String fit(Font font, String s, int maxWidth) {
        if (s == null) return "";
        if (font.width(s) <= maxWidth) return s;
        int ellW = font.width("…");
        StringBuilder b = new StringBuilder();
        for (int i = 0; i < s.length(); i++) { if (font.width(b.toString() + s.charAt(i)) + ellW > maxWidth) break; b.append(s.charAt(i)); }
        return b + "…";
    }
    private static final String[] GLYPHS = {
        "11110 10001 10001 11110 10001 10001 11110","10001 10001 10001 10001 10001 10001 01110",
        "11111 00100 00100 00100 00100 00100 11111","10000 10000 10000 10000 10000 10000 11111",
        "11110 10001 10001 10001 10001 10001 11110","10001 11011 10101 10101 10001 10001 10001",
        "01110 10001 10001 11111 10001 10001 10001","11111 00100 00100 00100 00100 00100 00100",
        "11111 10000 10000 11110 10000 10000 11111"};
    public static int logoWidth(int scale) { return 9 * (5 * scale + scale) - scale; }
    public static void logo(GuiGraphicsExtractor g, int centerX, int y, int scale) {
        int x0 = centerX - logoWidth(scale) / 2;
        for (int pass = 0; pass < 2; pass++) for (int li = 0; li < 9; li++) {
            String[] rows = GLYPHS[li].split(" ");
            int lx = x0 + li * (5 * scale + scale);
            for (int ry = 0; ry < 7; ry++) for (int rx = 0; rx < 5; rx++) {
                if (rows[ry].charAt(rx) != '1') continue;
                int px = lx + rx * scale, py = y + ry * scale;
                if (pass == 0) g.fill(px + scale, py + scale, px + 2 * scale, py + 2 * scale, 0xFF0A0C10);
                else {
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
'''
print("part5 A written")
for name, src in F.items():
    open(os.path.join(OUT, name), "w", encoding="utf-8").write(src.lstrip("\n"))
# ==================== ЧАСТЬ 5B ====================
F = {}
F["BuildMateWorldRenderer.java"] = r'''
package ru.buildmate.client;
import java.util.ArrayList;
import java.util.HashSet;
import java.util.LinkedHashSet;
import java.util.List;
import java.util.Optional;
import java.util.Set;
import com.mojang.blaze3d.pipeline.RenderPipeline;
import com.mojang.blaze3d.systems.RenderSystem;
import com.mojang.blaze3d.vertex.DefaultVertexFormat;
import com.mojang.blaze3d.vertex.VertexConsumer;
import com.mojang.blaze3d.vertex.VertexFormat;
import com.mojang.renderpearl.api.buffers.GpuBufferSlice;
import com.mojang.renderpearl.api.commands.RenderPass;
import com.mojang.renderpearl.api.pipeline.BlendFunction;
import com.mojang.renderpearl.api.pipeline.ColorTargetState;
import com.mojang.renderpearl.api.pipeline.CompareOp;
import com.mojang.renderpearl.api.pipeline.DepthStencilState;
import com.mojang.renderpearl.api.pipeline.PrimitiveTopology;
import org.joml.Matrix4f;
import org.joml.Matrix4fc;
import org.joml.Vector3f;
import org.joml.Vector4f;
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientLifecycleEvents;
import net.fabricmc.fabric.api.client.rendering.v1.level.LevelExtractionEvents;
import net.fabricmc.fabric.api.client.rendering.v1.level.LevelRenderEvents;
import net.fabricmc.fabric.api.client.rendering.v1.level.LevelTerrainRenderContext;
import net.fabricmc.fabric.api.client.rendering.v1.level.LevelTranslucentRenderContext;
import net.minecraft.client.Minecraft;
import net.minecraft.client.renderer.BindGroupLayouts;
import net.minecraft.client.renderer.StagedVertexBuffer;
import net.minecraft.client.renderer.pipeline.RenderPipelines;
import net.minecraft.client.renderer.rendertype.RenderType;
import net.minecraft.client.renderer.texture.TextureAtlas;
import net.minecraft.client.renderer.texture.TextureResources;
import net.minecraft.resources.Identifier;
import net.minecraft.world.phys.Vec3;
public final class BuildMateWorldRenderer {
    private static final int MAX_RENDER_BLOCKS_PER_FRAME = 60_000;
    private static final int MAX_OVERLAYS_PER_FRAME = 20_000;
    private static final double MAX_RENDER_DISTANCE_SQUARED = 192.0 * 192.0;
    private static final float BLUE_R = 0.45f, BLUE_G = 0.72f, BLUE_B = 0.95f;
    private static RenderPipeline texPipeline;
    private static RenderPipeline colorPipeline;
    private static final Vector4f COLOR_MODULATOR = new Vector4f(1f, 1f, 1f, 1f);
    private static final Vector3f MODEL_OFFSET = new Vector3f();
    private static final Matrix4f TEXTURE_MATRIX = new Matrix4f();
    private static final StagedVertexBuffer TEX_BUFFER = new StagedVertexBuffer(() -> "BuildMate Hologram Textured Buffer", RenderType.SMALL_BUFFER_SIZE * 16);
    private static final StagedVertexBuffer COLOR_BUFFER = new StagedVertexBuffer(() -> "BuildMate Hologram Color Buffer", RenderType.SMALL_BUFFER_SIZE * 4);
    private static List<BuildMateHologram.Voxel> extracted = List.of();
    private static List<BuildMateHologram.Overlay> extractedOverlays = List.of();
    private static List<BuildMateHologram.Voxel> occupancySource = List.of();
    private static Set<Long> occupiedAll = Set.of();
    private static StagedVertexBuffer.Draw texDraw, colorDraw;
    private static boolean registered;
    private static Identifier blockAtlasId;
    private static boolean atlasLookupFailed;
    private BuildMateWorldRenderer() { }
    public static void refreshDepth() {
        boolean occluded = BuildMateConfig.occlusion();
        DepthStencilState depth = occluded ? new DepthStencilState(CompareOp.LESS_THAN_OR_EQUAL, false) : null;
        texPipeline = RenderPipeline.builder(RenderPipelines.GLOBALS_SNIPPET)
                .withLocation(Identifier.fromNamespaceAndPath(BuildMateClient.MOD_ID, "pipeline/hologram_textured"))
                .withBindGroupLayout(BindGroupLayouts.PROJECTION).withBindGroupLayout(BindGroupLayouts.DYNAMIC_TRANSFORMS)
                .withBindGroupLayout(BindGroupLayouts.SAMPLER0)
                .withFragmentShader("core/position_tex_color").withCull(false).withVertexShader("core/position_tex_color")
                .withVertexBinding(0, DefaultVertexFormat.POSITION_TEX_COLOR).withPrimitiveTopology(PrimitiveTopology.QUADS)
                .withColorTargetState(new ColorTargetState(BlendFunction.TRANSLUCENT))
                .withDepthStencilState(depth == null ? Optional.empty() : Optional.of(depth)).build();
        colorPipeline = RenderPipeline.builder(RenderPipelines.GLOBALS_SNIPPET)
                .withLocation(Identifier.fromNamespaceAndPath(BuildMateClient.MOD_ID, "pipeline/hologram"))
                .withBindGroupLayout(BindGroupLayouts.PROJECTION).withBindGroupLayout(BindGroupLayouts.DYNAMIC_TRANSFORMS)
                .withFragmentShader("core/position_color").withCull(false).withVertexShader("core/position_color")
                .withVertexBinding(0, DefaultVertexFormat.POSITION_COLOR).withPrimitiveTopology(PrimitiveTopology.QUADS)
                .withColorTargetState(new ColorTargetState(BlendFunction.TRANSLUCENT))
                .withDepthStencilState(depth == null ? Optional.empty() : Optional.of(depth)).build();
    }
    public static void register() {
        if (registered) return;
        registered = true;
        refreshDepth();
        LevelExtractionEvents.END_EXTRACTION.register(context -> {
            extracted = BuildMateHologram.snapshot();
            extractedOverlays = BuildMateHologram.overlaySnapshot();
            Set<String> states = new LinkedHashSet<>();
            for (BuildMateHologram.Voxel v : extracted) states.add(v.state());
            BuildMateBlockModels.warm(states);
        });
        LevelRenderEvents.BEFORE_RENDER_PASS.register(BuildMateWorldRenderer::prepare);
        LevelRenderEvents.BEFORE_TRANSLUCENT_TERRAIN.register(BuildMateWorldRenderer::draw);
        LevelRenderEvents.AFTER_RENDER_PASS.register(i -> { TEX_BUFFER.endFrame(); COLOR_BUFFER.endFrame(); });
        ClientLifecycleEvents.CLIENT_STOPPING.register(c -> { TEX_BUFFER.close(); COLOR_BUFFER.close(); });
    }
    private static void prepare(LevelTerrainRenderContext context) {
        texDraw = null; colorDraw = null;
        List<BuildMateHologram.Voxel> source = extracted;
        if (source.isEmpty() && extractedOverlays.isEmpty()) return;
        if (source != occupancySource) {
            Set<Long> occ = new HashSet<>(Math.max(16, source.size() * 2));
            for (BuildMateHologram.Voxel v : source) occ.add(positionKey(v.x(), v.y(), v.z()));
            occupiedAll = occ; occupancySource = source;
        }
        Vec3 camera = context.levelState().cameraRenderState.pos;
        Matrix4f cm = new Matrix4f();
        cm.translate((float) -camera.x, (float) -camera.y, (float) -camera.z);
        List<BuildMateHologram.Voxel> visible = new ArrayList<>(Math.min(source.size(), MAX_RENDER_BLOCKS_PER_FRAME));
        for (BuildMateHologram.Voxel v : source) {
            double dx = v.x() + 0.5 - camera.x, dy = v.y() + 0.5 - camera.y, dz = v.z() + 0.5 - camera.z;
            if (dx * dx + dy * dy + dz * dz > MAX_RENDER_DISTANCE_SQUARED) continue;
            visible.add(v);
            if (visible.size() >= MAX_RENDER_BLOCKS_PER_FRAME) break;
        }
        boolean hasTex = false, hasColor = false;
        VertexConsumer texOut = null, colorOut = null;
        boolean useTex = blockAtlas() != null;
        for (BuildMateHologram.Voxel v : visible) {
            List<BuildMateBlockModels.Quad> quads = BuildMateBlockModels.quads(v.state());
            if (useTex && !quads.isEmpty()) {
                if (texOut == null) { texDraw = appendDraw(TEX_BUFFER, texPipeline); texOut = TEX_BUFFER.getVertexBuilder(texDraw); }
                emitModel(texOut, cm, v, quads); hasTex = true;
            } else {
                if (colorOut == null) { colorDraw = appendDraw(COLOR_BUFFER, colorPipeline); colorOut = COLOR_BUFFER.getVertexBuilder(colorDraw); }
                emitCube(colorOut, cm, v.x(), v.y(), v.z(), BLUE_R, BLUE_G, BLUE_B, v.alpha(), occupiedAll, true, 0f); hasColor = true;
            }
        }
        int oc = 0;
        for (BuildMateHologram.Overlay o : extractedOverlays) {
            double dx = o.x() + 0.5 - camera.x, dy = o.y() + 0.5 - camera.y, dz = o.z() + 0.5 - camera.z;
            if (dx * dx + dy * dy + dz * dz > MAX_RENDER_DISTANCE_SQUARED) continue;
            if (colorOut == null) { colorDraw = appendDraw(COLOR_BUFFER, colorPipeline); colorOut = COLOR_BUFFER.getVertexBuilder(colorDraw); }
            if (o.kind() == 0) emitCube(colorOut, cm, o.x(), o.y(), o.z(), 0.92f, 0.30f, 0.26f, 0.5f, Set.of(), false, 0.004f);
            else emitCube(colorOut, cm, o.x(), o.y(), o.z(), 0.66f, 0.44f, 0.90f, 0.5f, Set.of(), false, 0.004f);
            hasColor = true;
            if (++oc >= MAX_OVERLAYS_PER_FRAME) break;
        }
        if (hasTex) TEX_BUFFER.upload();
        if (hasColor) COLOR_BUFFER.upload();
        if (!hasTex) texDraw = null;
        if (!hasColor) colorDraw = null;
    }
    private static StagedVertexBuffer.Draw appendDraw(StagedVertexBuffer buffer, RenderPipeline pipeline) {
        VertexFormat format = pipeline.getVertexFormatBinding(0);
        assert format != null;
        PrimitiveTopology topology = pipeline.getPrimitiveTopology();
        return buffer.appendDraw(format, topology, topology == PrimitiveTopology.QUADS ? RenderSystem.getProjectionType().vertexSorting() : null);
    }
    private static void emitModel(VertexConsumer out, Matrix4fc m, BuildMateHologram.Voxel v, List<BuildMateBlockModels.Quad> quads) {
        float x = v.x(), y = v.y(), z = v.z();
        for (BuildMateBlockModels.Quad q : quads) {
            float s = q.shade(); float r = BLUE_R * s, g = BLUE_G * s, b = BLUE_B * s;
            float[] p = q.pos(); float[] uv = q.uv();
            for (int i = 0; i < 4; i++) out.addVertex(m, x + p[i*3], y + p[i*3+1], z + p[i*3+2]).setColor(r, g, b, v.alpha()).setUv(uv[i*2], uv[i*2+1]);
        }
    }
    private static void emitCube(VertexConsumer out, Matrix4fc m, int x, int y, int z, float r, float g, float b, float a, Set<Long> occ, boolean cull, float pad) {
        float x0 = x - pad, y0 = y - pad, z0 = z - pad, x1 = x + 1 + pad, y1 = y + 1 + pad, z1 = z + 1 + pad;
        if (!cull || !occ.contains(positionKey(x, y, z + 1))) quad(m, out, x0,y0,z1, x1,y0,z1, x1,y1,z1, x0,y1,z1, r*.82f,g*.82f,b*.82f,a);
        if (!cull || !occ.contains(positionKey(x, y, z - 1))) quad(m, out, x1,y0,z0, x0,y0,z0, x0,y1,z0, x1,y1,z0, r*.82f,g*.82f,b*.82f,a);
        if (!cull || !occ.contains(positionKey(x - 1, y, z))) quad(m, out, x0,y0,z0, x0,y0,z1, x0,y1,z1, x0,y1,z0, r*.68f,g*.68f,b*.68f,a);
        if (!cull || !occ.contains(positionKey(x + 1, y, z))) quad(m, out, x1,y0,z1, x1,y0,z0, x1,y1,z0, x1,y1,z1, r*.68f,g*.68f,b*.68f,a);
        if (!cull || !occ.contains(positionKey(x, y + 1, z))) quad(m, out, x0,y1,z1, x1,y1,z1, x1,y1,z0, x0,y1,z0, r,g,b,a);
        if (!cull || !occ.contains(positionKey(x, y - 1, z))) quad(m, out, x0,y0,z0, x1,y0,z0, x1,y0,z1, x0,y0,z1, r*.55f,g*.55f,b*.55f,a);
    }
    private static void quad(Matrix4fc m, VertexConsumer out, float x1,float y1,float z1,float x2,float y2,float z2,float x3,float y3,float z3,float x4,float y4,float z4,float r,float g,float b,float a) {
        out.addVertex(m,x1,y1,z1).setColor(r,g,b,a); out.addVertex(m,x2,y2,z2).setColor(r,g,b,a);
        out.addVertex(m,x3,y3,z3).setColor(r,g,b,a); out.addVertex(m,x4,y4,z4).setColor(r,g,b,a);
    }
    private static long positionKey(int x, int y, int z) { return (((long)x & 0x3FFFFFFL) << 38) | (((long)z & 0x3FFFFFFL) << 12) | ((long)y & 0xFFFL); }
    private static TextureResources blockAtlas() {
        var manager = Minecraft.getInstance().getAtlasManager();
        if (blockAtlasId == null && !atlasLookupFailed) {
            manager.forEach((id, atlas) -> {
                if (blockAtlasId != null) return;
                if (TextureAtlas.LOCATION_BLOCKS.equals(atlas.location()) || id.getPath().equals("blocks") || id.getPath().contains("atlas/blocks")) blockAtlasId = id;
            });
            if (blockAtlasId == null) atlasLookupFailed = true;
        }
        if (blockAtlasId == null) return null;
        try { return manager.getAtlasOrThrow(blockAtlasId).getTexture(); }
        catch (RuntimeException e) { blockAtlasId = null; atlasLookupFailed = false; return null; }
    }
    private static void draw(LevelTranslucentRenderContext context) {
        if (context.oitStage() != null) return;
        RenderPass rp = context.renderPass();
        if (texDraw != null) {
            StagedVertexBuffer.ExecuteInfo info = TEX_BUFFER.getExecuteInfo(texDraw);
            TextureResources atlas = blockAtlas();
            if (info != null && atlas != null) {
                rp.pushDebugGroup(() -> "BuildMate Hologram Textured");
                execute(rp, texPipeline, info);
                rp.setUniform("Sampler0", atlas.textureView(), atlas.sampler());
                rp.drawIndexed(info.indexCount(), 1, info.firstIndex(), info.baseVertex(), 0);
                rp.popDebugGroup();
            }
        }
        if (colorDraw != null) {
            StagedVertexBuffer.ExecuteInfo info = COLOR_BUFFER.getExecuteInfo(colorDraw);
            if (info != null) {
                rp.pushDebugGroup(() -> "BuildMate Hologram Overlay");
                execute(rp, colorPipeline, info);
                rp.drawIndexed(info.indexCount(), 1, info.firstIndex(), info.baseVertex(), 0);
                rp.popDebugGroup();
            }
        }
    }
    private static void execute(RenderPass rp, RenderPipeline pipeline, StagedVertexBuffer.ExecuteInfo info) {
        GpuBufferSlice dt = RenderSystem.getDynamicUniforms().writeTransform(RenderSystem.getModelViewMatrixCopy(), COLOR_MODULATOR, MODEL_OFFSET, TEXTURE_MATRIX);
        rp.setPipeline(RenderSystem.getCompiledPipeline(pipeline, rp.activeSubpass()));
        RenderSystem.bindDefaultUniforms(rp);
        rp.setUniform("DynamicTransforms", dt);
        rp.setVertexBuffer(0, info.vertexBuffer().slice());
        rp.setIndexBuffer(info.indexBuffer(), info.indexType());
    }
}
'''
F["BuildMateEasyPlace.java"] = r'''
package ru.buildmate.client;
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
import net.fabricmc.fabric.api.event.player.UseBlockCallback;
import net.fabricmc.fabric.api.event.player.UseItemCallback;
import net.minecraft.client.Minecraft;
import net.minecraft.core.BlockPos;
import net.minecraft.core.Direction;
import net.minecraft.core.registries.BuiltInRegistries;
import net.minecraft.world.InteractionHand;
import net.minecraft.world.InteractionResult;
import net.minecraft.world.entity.player.Inventory;
import net.minecraft.world.entity.player.Player;
import net.minecraft.world.item.ItemStack;
import net.minecraft.world.level.Level;
import net.minecraft.world.inventory.ContainerInput;
import net.minecraft.world.phys.BlockHitResult;
import net.minecraft.world.phys.Vec3;
public final class BuildMateEasyPlace {
    private static boolean enabled = false;
    private static int cooldown;
    private BuildMateEasyPlace() { }
    public static boolean isEnabled() { return enabled; }
    public static void toggle() { enabled = !enabled; }
    public static void register() {
        UseBlockCallback.EVENT.register(BuildMateEasyPlace::onUseBlock);
        UseItemCallback.EVENT.register(BuildMateEasyPlace::onUseItem);
        ClientTickEvents.END_CLIENT_TICK.register(BuildMateEasyPlace::tick);
    }
    private static InteractionResult onUseBlock(Player player, Level level, InteractionHand hand, BlockHitResult hit) {
        if (!enabled) return InteractionResult.PASS;
        Minecraft mc = Minecraft.getInstance();
        if (mc.player == null || mc.gui.screen() != null) return InteractionResult.PASS;
        BlockPos target = hit.getBlockPos().relative(hit.getDirection());
        String need = BuildMateHologram.focusedExpectedIdAt(target.getX(), target.getY(), target.getZ());
        if (need != null) return InteractionResult.FAIL; // we place it ourselves in tick
        if (BuildMateConfig.fastBuildOnlyInside()) return InteractionResult.FAIL;
        return InteractionResult.PASS;
    }
    private static InteractionResult onUseItem(Player player, Level level, InteractionHand hand) {
        if (!enabled) return InteractionResult.PASS;
        if (BuildMateConfig.fastBuildOnlyInside()) return InteractionResult.FAIL;
        return InteractionResult.PASS;
    }
    private static void tick(Minecraft mc) {
        if (cooldown > 0) cooldown--;
        if (!enabled || mc.player == null || mc.level == null || mc.gui.screen() != null) return;
        if (!mc.options.keyUse.isDown()) return;
        if (!BuildMateHologram.hasFocused()) return;
        if (cooldown > 0) return;
        BlockPos target = raycastHologram(mc);
        if (target == null) return;
        String need = BuildMateHologram.focusedExpectedIdAt(target.getX(), target.getY(), target.getZ());
        if (need == null) return;
        if (!mc.level.getBlockState(target).isAir()) return;
        if (!selectItem(mc, need)) return;
        for (Direction d : Direction.values()) {
            BlockPos neighbor = target.relative(d);
            if (!mc.level.getBlockState(neighbor).isAir()) {
                BlockHitResult hit = new BlockHitResult(Vec3.atCenterOf(neighbor), d.getOpposite(), neighbor, false);
                try { mc.gameMode.useItemOn(mc.player, InteractionHand.MAIN_HAND, hit); } catch (Throwable t) { }
                cooldown = 4;
                return;
            }
        }
    }
    private static BlockPos raycastHologram(Minecraft mc) {
        Vec3 eye = mc.player.getEyePosition();
        Vec3 dir = mc.player.getLookAngle();
        double reach = mc.player.blockInteractionRange();
        for (double t = 0; t < reach; t += 0.05) {
            Vec3 p = eye.add(dir.scale(t));
            BlockPos cell = BlockPos.containing(p);
            if (BuildMateHologram.focusedExpectedIdAt(cell.getX(), cell.getY(), cell.getZ()) != null
                    && mc.level.getBlockState(cell).isAir()) return cell;
        }
        return null;
    }
    private static boolean selectItem(Minecraft mc, String need) {
        Inventory inv = mc.player.getInventory();
        ItemStack held = inv.getSelectedItem();
        if (!held.isEmpty() && idOf(held).equals(need)) return true;
        for (int i = 0; i < 9; i++) {
            ItemStack s = inv.getItem(i);
            if (!s.isEmpty() && idOf(s).equals(need)) { inv.setSelectedSlot(i); return true; }
        }
        int dest = inv.getSelectedSlot();
        for (int i = 9; i < 36; i++) {
            ItemStack s = inv.getItem(i);
            if (!s.isEmpty() && idOf(s).equals(need)) {
                try { mc.gameMode.handleContainerInput(mc.player.inventoryMenu.containerId, i, dest, ContainerInput.SWAP, mc.player); return true; }
                catch (Throwable t) { return false; }
            }
        }
        return false;
    }
    private static String idOf(ItemStack stack) { return BuiltInRegistries.ITEM.getKey(stack.getItem()).toString(); }
}
'''
print("part5 B written")
for name, src in F.items():
    open(os.path.join(OUT, name), "w", encoding="utf-8").write(src.lstrip("\n"))
# ==================== ЧАСТЬ 5C ====================
F = {}
F["BuildMateClient.java"] = r'''
package ru.buildmate.client;
import com.mojang.blaze3d.platform.InputConstants;
import net.fabricmc.api.ClientModInitializer;
import net.fabricmc.fabric.api.client.event.lifecycle.v1.ClientTickEvents;
import net.fabricmc.fabric.api.client.keymapping.v1.KeyMappingContext;
import net.fabricmc.fabric.api.client.keymapping.v1.KeyMappingHelper;
import net.minecraft.client.KeyMapping;
import net.minecraft.client.Minecraft;
import net.minecraft.resources.Identifier;
import net.minecraft.world.phys.BlockHitResult;
public final class BuildMateClient implements ClientModInitializer {
    public static final String MOD_ID = "buildmate";
    private static final KeyMapping.Category CATEGORY = KeyMapping.Category.register(Identifier.fromNamespaceAndPath(MOD_ID, "main"));
    private static KeyMapping openMenu, toggleHologram, moveWest, moveEast, moveNorth, moveSouth,
            moveDown, moveUp, rotateLeft, rotateRight, layerDown, layerUp, opacityDown, opacityUp, fastBuild;
    private static boolean firstRunWindowOpened;
    private static int firstRunTicks;
    @Override
    public void onInitializeClient() {
        BuildMateConfig.load();
        BuildMateFiles.ensureFolders();
        openMenu = register("key.buildmate.open_menu", InputConstants.KEY_G);
        toggleHologram = register("key.buildmate.toggle_hologram", InputConstants.KEY_H);
        moveWest = register("key.buildmate.move_west", InputConstants.KEY_J);
        moveEast = register("key.buildmate.move_east", InputConstants.KEY_L);
        moveNorth = register("key.buildmate.move_north", InputConstants.KEY_I);
        moveSouth = register("key.buildmate.move_south", InputConstants.KEY_K);
        moveDown = register("key.buildmate.move_down", InputConstants.KEY_U);
        moveUp = register("key.buildmate.move_up", InputConstants.KEY_O);
        rotateLeft = register("key.buildmate.rotate_left", InputConstants.KEY_N);
        rotateRight = register("key.buildmate.rotate_right", InputConstants.KEY_M);
        layerDown = register("key.buildmate.layer_down", InputConstants.KEY_PAGEDOWN);
        layerUp = register("key.buildmate.layer_up", InputConstants.KEY_PAGEUP);
        opacityDown = register("key.buildmate.opacity_down", InputConstants.KEY_COMMA);
        opacityUp = register("key.buildmate.opacity_up", InputConstants.KEY_PERIOD);
        fastBuild = register("key.buildmate.fast_build", InputConstants.KEY_B);
        BuildMateWorldRenderer.register();
        BuildMateHud.register();
        BuildMateEasyPlace.register();
        ClientTickEvents.END_CLIENT_TICK.register(client -> {
            BuildMateHologram.handleWorldChange(client.level);
            if (!firstRunWindowOpened && !BuildMateConfig.welcomeCompleted() && client.player != null) {
                firstRunTicks++;
                if (firstRunTicks >= 40 && client.gui.screen() == null) { firstRunWindowOpened = true; client.setScreenAndShow(new BuildMateScreen()); }
            }
            consume(openMenu, client, () -> client.setScreenAndShow(new BuildMateScreen()));
            consume(toggleHologram, client, BuildMateHologram::toggleFocusedVisibility);
            consume(fastBuild, client, BuildMateEasyPlace::toggle);
            consume(moveWest, client, () -> BuildMateHologram.moveFocusedRelative(client.player, -1, 0));
            consume(moveEast, client, () -> BuildMateHologram.moveFocusedRelative(client.player, 1, 0));
            consume(moveNorth, client, () -> BuildMateHologram.moveFocusedRelative(client.player, 0, 1));
            consume(moveSouth, client, () -> BuildMateHologram.moveFocusedRelative(client.player, 0, -1));
            consume(moveDown, client, () -> BuildMateHologram.moveFocused(0, -1, 0));
            consume(moveUp, client, () -> BuildMateHologram.moveFocused(0, 1, 0));
            consume(rotateLeft, client, () -> BuildMateHologram.rotateFocused(-1));
            consume(rotateRight, client, () -> BuildMateHologram.rotateFocused(1));
            consume(layerDown, client, () -> BuildMateHologram.changeLayerFocused(-1));
            consume(layerUp, client, () -> BuildMateHologram.changeLayerFocused(1));
            consume(opacityDown, client, () -> BuildMateHologram.adjustOpacityFocused(-0.05f));
            consume(opacityUp, client, () -> BuildMateHologram.adjustOpacityFocused(0.05f));
            BuildMateHologram.tick(client.level, client.player);
            if (client.hitResult instanceof BlockHitResult blockHit) BuildMateHologram.recheckAround(client.level, blockHit.getBlockPos());
        });
    }
    private static KeyMapping register(String key, int def) {
        return KeyMappingHelper.registerKeyMapping(new KeyMapping(key, InputConstants.Type.KEYBOARD, def, CATEGORY), KeyMappingContext.IN_GAME);
    }
    private static void consume(KeyMapping m, Minecraft c, Runnable a) {
        while (m.consumeClick()) if (c.player != null && c.gui.screen() == null) a.run();
    }
    public static String keyLabel(KeyMapping m) { return m == null || m.isUnbound() ? "—" : m.getTranslatedKeyMessage().getString(); }
    public static String keyLabelOpen() { return keyLabel(openMenu); }
    public static String keyLabelFastBuild() { return keyLabel(fastBuild); }
    public static String movementHint() { return "Движение: " + keyLabel(moveNorth) + "/" + keyLabel(moveSouth) + " · " + keyLabel(moveWest) + "/" + keyLabel(moveEast); }
    public static String heightRotationHint() { return "Высота: " + keyLabel(moveUp) + "/" + keyLabel(moveDown) + " · Поворот: " + keyLabel(rotateLeft) + "/" + keyLabel(rotateRight); }
    public static String layerOpacityHint() { return "Слои: " + keyLabel(layerUp) + "/" + keyLabel(layerDown) + " · Вид: " + keyLabel(opacityUp) + "/" + keyLabel(opacityDown); }
    public static String menuVisibilityHint() { return "Меню: " + keyLabel(openMenu) + " · Голограмма: " + keyLabel(toggleHologram); }
    public static String openMenuHint() { return "Меню BuildMate: " + keyLabel(openMenu); }
    public static void openMenu() { Minecraft.getInstance().setScreenAndShow(new BuildMateScreen()); }
}
'''
F["BuildMateSettingsScreen.java"] = r'''
package ru.buildmate.client;
import net.minecraft.client.gui.GuiGraphicsExtractor;
import net.minecraft.client.gui.components.Button;
import net.minecraft.client.gui.screens.Screen;
import net.minecraft.network.chat.Component;
public final class BuildMateSettingsScreen extends Screen {
    private final Screen parent;
    public BuildMateSettingsScreen(Screen parent) { super(Component.literal("BuildMate — настройки")); this.parent = parent; }
    @Override protected void init() {
        clearWidgets();
        int pw = Math.min(440, Math.max(300, width - 24));
        int ph = Math.min(420, Math.max(340, height - 20));
        int left = (width - pw) / 2, top = (height - ph) / 2;
        int bw = pw - 36; int y = top + 52; int step = 28;
        addRenderableWidget(Button.builder(Component.literal("Оформление: " + (BuildMateConfig.theme() == BuildMateConfig.Theme.CLASSIC ? "классическое" : "тёплый камень")), b -> { BuildMateConfig.cycleTheme(); rebuildWidgets(); }).bounds(left + 18, y, bw, 20).build()); y += step;
        addRenderableWidget(Button.builder(Component.literal("Подсказки: " + (BuildMateConfig.tipsEnabled() ? "вкл" : "выкл")), b -> { BuildMateConfig.toggleTips(); rebuildWidgets(); }).bounds(left + 18, y, bw, 20).build()); y += step;
        addRenderableWidget(Button.builder(Component.literal("Проверка постройки: " + (BuildMateConfig.verificationEnabled() ? "вкл" : "выкл")), b -> { BuildMateConfig.toggleVerification(); rebuildWidgets(); }).bounds(left + 18, y, bw, 20).build()); y += step;
        addRenderableWidget(Button.builder(Component.literal("Только доступные блоки: " + (BuildMateConfig.onlyAvailable() ? "вкл" : "выкл")), b -> { BuildMateConfig.toggleOnlyAvailable(); rebuildWidgets(); }).bounds(left + 18, y, bw, 20).build()); y += step;
        addRenderableWidget(Button.builder(Component.literal("Прятать голограмму за блоками: " + (BuildMateConfig.occlusion() ? "вкл" : "выкл")), b -> { BuildMateConfig.toggleOcclusion(); rebuildWidgets(); }).bounds(left + 18, y, bw, 20).build()); y += step;
        addRenderableWidget(Button.builder(Component.literal("Быстрая постройка: " + (BuildMateEasyPlace.isEnabled() ? "вкл" : "выкл") + " (клавиша " + BuildMateClient.keyLabelFastBuild() + ")"), b -> { BuildMateEasyPlace.toggle(); rebuildWidgets(); }).bounds(left + 18, y, bw, 20).build()); y += step;
        addRenderableWidget(Button.builder(Component.literal("Ставить только внутри голограммы: " + (BuildMateConfig.fastBuildOnlyInside() ? "вкл" : "выкл")), b -> { BuildMateConfig.toggleFastBuildOnlyInside(); rebuildWidgets(); }).bounds(left + 18, y, bw, 20).build()); y += step;
        addRenderableWidget(Button.builder(Component.literal("Открыть папку чертежей"), b -> BuildMateFiles.openFolder()).bounds(left + 18, y, bw, 20).build()); y += step;
        addRenderableWidget(Button.builder(Component.literal("Готово"), b -> onClose()).bounds(width / 2 - 68, top + ph - 26, 136, 20).build());
    }
    @Override public void extractRenderState(GuiGraphicsExtractor graphics) {
        int pw = Math.min(440, Math.max(300, width - 24));
        int ph = Math.min(420, Math.max(340, height - 20));
        int left = (width - pw) / 2, top = (height - ph) / 2;
        graphics.fill(0, 0, width, height, BuildMateGui.dim());
        BuildMateGui.panel(graphics, left, top, pw, ph);
        BuildMateGui.accentLine(graphics, left + 1, top + 1, pw - 2);
        BuildMateGui.logo(graphics, width / 2, top + 10, 2);
        graphics.centeredText(font, Component.literal("Настройки"), width / 2, top + 30, BuildMateGui.gold());
        graphics.centeredText(font, Component.literal(BuildMateGui.fit(font, "Быстрая постройка: зажми ПКМ — мод сам возьмёт нужный блок и поставит по голограмме (в т.ч. по воздуху).", pw - 40)), width / 2, top + ph - 38, BuildMateGui.muted());
        super.extractRenderState(graphics);
    }
    @Override public void onClose() { if (minecraft != null) minecraft.setScreenAndShow(parent); }
}
'''
for name, src in F.items():
    open(os.path.join(OUT, name), "w", encoding="utf-8").write(src.lstrip("\n"))
print("BuildMate part5 complete")
