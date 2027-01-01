package vn.studio.smarthome;

import android.app.Activity;
import android.os.Bundle;
import android.hardware.ConsumerIrManager;
import android.graphics.Typeface;
import android.graphics.drawable.GradientDrawable;
import android.content.res.ColorStateList;
import android.graphics.drawable.RippleDrawable;
import android.widget.*;
import org.json.*;
import java.io.InputStream;
import java.util.Scanner;

public class Main extends Activity {
    private static final int INK = 0xff211d19, ACCENT = 0xffb84c08, PAPER = 0xfffff6ed;
    private ConsumerIrManager ir;
    private JSONObject signals;
    private LinearLayout panel;
    private TextView status;
    private boolean ready;
    private TextView display;
    private Button powerButton;
    private boolean lastPowerOn;

    private void refreshPower() {
        String next = lastPowerOn ? "Tắt" : "Bật";
        powerButton.setText("⏻");
        powerButton.setContentDescription(next + " điều hòa");
    }

    private void sendPower(boolean turnOn) {
        // The capture names are reversed on this remote: Off carries the ON bit.
        String capture = turnOn ? "Off" : "POWER_ON";
        send(capture, turnOn ? "Bật" : "Tắt", temperature, mode, turnOn);
    }

    private void addPowerButton(LinearLayout header) {
        powerButton = new Button(this);
        GradientDrawable circle = new GradientDrawable();
        circle.setShape(GradientDrawable.OVAL);
        circle.setColor(ACCENT);
        powerButton.setBackground(new RippleDrawable(ColorStateList.valueOf(0x55ffffff), circle, null));
        powerButton.setTextColor(-1);
        powerButton.setTextSize(28);
        powerButton.setAllCaps(false);
        powerButton.setPadding(0, 0, 0, 0);
        LinearLayout.LayoutParams size = new LinearLayout.LayoutParams(dp(56), dp(56));
        size.gravity = android.view.Gravity.CENTER_HORIZONTAL;
        header.addView(powerButton, size);
        powerButton.setEnabled(ready);
        lastPowerOn = getPreferences(0).getBoolean("lastPowerOn", false);
        refreshPower();
        powerButton.setOnClickListener(v -> sendPower(!lastPowerOn));
        powerButton.setOnLongClickListener(v -> {
            new android.app.AlertDialog.Builder(this).setTitle("Gửi lệnh nguồn")
                .setItems(new String[]{"Bật", "Tắt"}, (dialog, choice) -> sendPower(choice == 0)).show();
            return true;
        });
    }
    private int temperature, mode;
    private static final String[] MODES = {"Cool · Làm lạnh", "Dry · Hút ẩm", "Auto · Tự động", "Heat · Sưởi"};
    private static final int[] MODE_BITS = {3, 2, 0, 4};
    private final Button[] modeKeys = new Button[MODES.length];

    private void refreshDisplay() {
        display.setText(temperature + "°C");
        for (int i = 0; i < modeKeys.length; i++) {
            Button button = modeKeys[i];
            if (button == null) continue;
            button.setSelected(i == mode);
            style(button, i == mode ? ACCENT : PAPER, 15);
            button.setTextColor(i == mode ? -1 : INK);
        }
    }

    // The second Panasonic frame starts at pulse 132. Each byte has eight
    // mark/space pairs, least significant bit first.
    private static int readByte(int[] pulses, int index) {
        int value = 0;
        for (int bit = 0; bit < 8; bit++) {
            if (pulses[135 + 16 * index + 2 * bit] > 800) value |= 1 << bit;
        }
        return value;
    }

    private static void writeByte(int[] pulses, int index, int value) {
        for (int bit = 0; bit < 8; bit++) {
            pulses[135 + 16 * index + 2 * bit] = (value & (1 << bit)) == 0 ? 450 : 1300;
        }
    }

    static void configure(int[] pulses, int degrees, int modeBits, boolean power) {
        if (pulses.length != 439) return; // Short accessory commands have no thermostat fields.
        int flags = (readByte(pulses, 5) & 0x0e) | (modeBits << 4);
        writeByte(pulses, 5, flags | (power ? 1 : 0));
        writeByte(pulses, 6, (readByte(pulses, 6) & 0xc1) | (degrees << 1));
        int sum = 0;
        for (int i = 0; i < 18; i++) sum += readByte(pulses, i);
        writeByte(pulses, 18, sum & 255);
    }

    private int dp(int n) {
        return Math.round(n * getResources().getDisplayMetrics().density);
    }

    private TextView label(LinearLayout parent, String value, int size, boolean bold) {
        TextView text = new TextView(this);
        text.setText(value);
        text.setTextSize(size);
        text.setTextColor(INK);
        if (bold) text.setTypeface(Typeface.DEFAULT, Typeface.BOLD);
        parent.addView(text);
        return text;
    }

    private void style(Button key, int fill, int radius) {
        GradientDrawable bg = new GradientDrawable();
        bg.setCornerRadius(dp(radius));
        bg.setColor(fill);
        bg.setStroke(dp(1), fill == ACCENT ? ACCENT : 0xffd9c6b5);
        key.setBackground(new RippleDrawable(ColorStateList.valueOf(0x22bb580a), bg, null));
        key.setStateListAnimator(null);
    }

    private Button button(String name) {
        Button b = new Button(this);
        b.setText(name);
        b.setAllCaps(false);
        b.setTextColor(INK);
        b.setTextSize(16);
        b.setPadding(dp(4), 0, dp(4), 0);
        style(b, PAPER, 14);
        return b;
    }

    private void tempKey(LinearLayout row, int delta) {
        Button b = button(delta > 0 ? "+" : "−");
        b.setContentDescription(delta > 0 ? "Tăng nhiệt độ" : "Giảm nhiệt độ");
        b.setTextSize(29);
        style(b, PAPER, 28);
        b.setEnabled(ready);
        row.addView(b, dp(52), dp(52));
        b.setOnClickListener(v -> {
            int degrees = temperature + delta;
            if (degrees < 16 || degrees > 30) {
                status.setText("Khoảng nhiệt độ đặt: 16–30 °C.");
                return;
            }
            send(delta > 0 ? "TEMP+" : "TEMP-", degrees + " °C", degrees, mode, true);
        });
    }

    private void actionRow(String title, String[] names, String[] codes) {
        Button b = button(title + "   ›");
        b.setGravity(android.view.Gravity.START | android.view.Gravity.CENTER_VERTICAL);
        b.setPadding(dp(16), 0, dp(16), 0);
        LinearLayout.LayoutParams size = new LinearLayout.LayoutParams(-1, dp(52));
        size.topMargin = dp(8);
        panel.addView(b, size);
        b.setEnabled(ready);
        b.setOnClickListener(v -> {
            if (codes.length == 1) send(codes[0], names[0], temperature, mode, true);
            else new android.app.AlertDialog.Builder(this).setTitle(title)
                .setItems(names, (dialog, i) -> send(codes[i], names[i], temperature, mode, true))
                .setNegativeButton("Đóng", null).show();
        });
    }

    private void send(String code, String title, int degrees, int choice, boolean power) {
        try {
            JSONArray pattern = signals.getJSONArray(code);
            int[] pulses = new int[pattern.length()];
            for (int i = 0; i < pulses.length; i++) pulses[i] = pattern.getInt(i);
            configure(pulses, degrees, MODE_BITS[choice], power);
            ir.transmit(38000, pulses);
            if (pulses.length == 439) {
                temperature = degrees;
                mode = choice;
                lastPowerOn = power;
                refreshPower();
                getPreferences(0).edit().putBoolean("lastPowerOn", power).putInt("degrees", degrees).putInt("mode", choice).apply();
                refreshDisplay();
            }
            status.setText("Đã gửi · " + title);
        } catch (Exception e) {
            status.setText("Phát lệnh thất bại. Hãy thử lại.");
        }
    }

    private void modeRow() {
        LinearLayout row = new LinearLayout(this);
        panel.addView(row);
        String[] icons = {"❄", "♢", "⟳", "☀"};
        for (int choice : new int[]{2, 0, 1, 3}) {
            Button b = button(icons[choice] + "\n" + MODES[choice].split(" ")[0]);
            modeKeys[choice] = b;
            b.setContentDescription(MODES[choice]);
            b.setEnabled(ready);
            LinearLayout.LayoutParams size = new LinearLayout.LayoutParams(0, dp(64), 1);
            size.setMargins(dp(2), dp(6), dp(2), dp(4));
            row.addView(b, size);
            b.setOnClickListener(v -> send("MODE", MODES[choice], temperature, choice, true));
        }
    }

    @Override public void onCreate(Bundle state) {
        super.onCreate(state);
        getWindow().setStatusBarColor(PAPER);
        getWindow().getDecorView().setSystemUiVisibility(android.view.View.SYSTEM_UI_FLAG_LIGHT_STATUS_BAR);
        ScrollView scroll = new ScrollView(this);
        scroll.setBackgroundColor(PAPER);
        panel = new LinearLayout(this);
        panel.setOrientation(LinearLayout.VERTICAL);
        panel.setPadding(dp(16), dp(16), dp(16), dp(16));
        scroll.addView(panel);
        setContentView(scroll);
        temperature = getPreferences(0).getInt("degrees", 24);
        mode = getPreferences(0).getInt("mode", 0);
        status = new TextView(this);
        status.setTextColor(INK);
        status.setPadding(0, dp(8), 0, 0);
        status.setAccessibilityLiveRegion(android.view.View.ACCESSIBILITY_LIVE_REGION_POLITE);
        try (InputStream stream = getAssets().open("signals.json");
             Scanner reader = new Scanner(stream, "UTF-8")) {
            signals = new JSONObject(reader.useDelimiter("\\A").next());
            ir = (ConsumerIrManager)getSystemService(CONSUMER_IR_SERVICE);
            ready = ir != null && ir.hasIrEmitter();
            status.setText(ready ? "Hướng đầu phát về phía điều hòa." : "Điện thoại chưa nhận bộ phát hồng ngoại.");
        } catch (Exception e) {
            status.setText("Không thể khởi tạo điều khiển.");
        }
        LinearLayout header = new LinearLayout(this);
        panel.addView(header);
        LinearLayout brand = new LinearLayout(this);
        brand.setOrientation(LinearLayout.VERTICAL);
        header.addView(brand, new LinearLayout.LayoutParams(0, -2, 1));
        label(brand, "Panasonic", 32, true);
        label(brand, "CWA75C4179", 16, false);
        addPowerButton(header);

        ImageView hero = new ImageView(this);
        try (InputStream asset = getAssets().open("panasonic.webp")) {
            hero.setImageBitmap(android.graphics.BitmapFactory.decodeStream(asset));
            hero.setAdjustViewBounds(true);
            panel.addView(hero, -1, -2);
        } catch (java.io.IOException ignored) {
            // All controls remain available if the decorative asset is missing.
        }
        label(panel, "Nhiệt độ đặt", 17, true).setGravity(android.view.Gravity.CENTER);
        LinearLayout thermostat = new LinearLayout(this);
        thermostat.setGravity(android.view.Gravity.CENTER_VERTICAL);
        panel.addView(thermostat);
        tempKey(thermostat, -1);
        display = label(thermostat, "", 56, true);
        display.setGravity(android.view.Gravity.CENTER);
        display.setLayoutParams(new LinearLayout.LayoutParams(0, -2, 1));
        tempKey(thermostat, 1);
        label(panel, "Chế độ", 20, true).setPadding(0, dp(10), 0, 0);
        modeRow();
        refreshDisplay();
        actionRow("Tốc độ quạt", new String[]{"Tốc độ quạt"}, new String[]{"FAN SPD"});
        actionRow("Hướng gió", new String[]{"Cánh gió lên", "Cánh gió xuống"},
            new String[]{"AIR SWG UP", "AIR SWG DWN"});
        actionRow("Tiện ích", new String[]{"ECONAVI", "Auto Comfort", "Nano-G", "Mild Dry Cool", "Powerful / Quiet"},
            new String[]{"ECONAVI", "AUTO/COMFORT", "NANO-G", "MILD DRY COOL", "PWR QUIET"});
        panel.addView(status);
    }
}
