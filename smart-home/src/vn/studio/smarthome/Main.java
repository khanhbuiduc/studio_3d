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
    private static final int INK = 0xff133a40, TEAL = 0xff006d71, PAPER = 0xfff3f7f6;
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
        powerButton.setText("⏻\n" + next);
        powerButton.setContentDescription(next + " điều hòa");
    }

    private void sendPower(boolean turnOn) {
        // The capture names are reversed on this remote: Off carries the ON bit.
        String capture = turnOn ? "Off" : "POWER_ON";
        send(capture, turnOn ? "Bật" : "Tắt", temperature, mode, turnOn);
    }

    private void addPowerButton() {
        powerButton = new Button(this);
        GradientDrawable circle = new GradientDrawable();
        circle.setShape(GradientDrawable.OVAL);
        circle.setColor(TEAL);
        powerButton.setBackground(new RippleDrawable(ColorStateList.valueOf(0x55ffffff), circle, null));
        powerButton.setTextColor(-1);
        powerButton.setTextSize(19);
        powerButton.setAllCaps(false);
        powerButton.setPadding(0, 0, 0, 0);
        LinearLayout.LayoutParams size = new LinearLayout.LayoutParams(dp(84), dp(84));
        size.gravity = android.view.Gravity.CENTER_HORIZONTAL;
        panel.addView(powerButton, size);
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
        display.setText(temperature + " °C   ·   " + MODES[mode]);
        for (int i = 0; i < modeKeys.length; i++) {
            Button button = modeKeys[i];
            if (button == null) continue;
            button.setSelected(i == mode);
            button.setBackgroundTintList(ColorStateList.valueOf(i == mode ? TEAL : -1));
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

    private TextView label(String value, int size, boolean bold) {
        TextView text = new TextView(this);
        text.setText(value);
        text.setTextSize(size);
        text.setTextColor(INK);
        if (bold) text.setTypeface(Typeface.DEFAULT, Typeface.BOLD);
        panel.addView(text);
        return text;
    }

    private void section(String title) {
        label(title, 16, true).setPadding(0, dp(16), 0, dp(4));
    }

    private void pair(String left, String leftCode, String right, String rightCode) {
        LinearLayout row = new LinearLayout(this);
        panel.addView(row);
        key(row, left, leftCode);
        if (rightCode != null) key(row, right, rightCode);
    }

    private void key(LinearLayout row, String title, String code) {
        Button key = new Button(this);
        key.setText(title);
        key.setAllCaps(false);
        key.setTextSize(16);
        boolean primary = code.equals("POWER_ON");
        key.setTextColor(primary ? -1 : INK);
        GradientDrawable bg = new GradientDrawable();
        bg.setCornerRadius(dp(14));
        bg.setColor(primary ? TEAL : -1);
        bg.setStroke(dp(1), 0xffc8dad8);
        key.setBackground(new RippleDrawable(ColorStateList.valueOf(0x33228585), bg, null));
        LinearLayout.LayoutParams params = new LinearLayout.LayoutParams(0, -2, 1);
        params.setMargins(dp(2),dp(3),dp(2),dp(3));
        key.setMinHeight(dp(50));
        row.addView(key, params);
        key.setEnabled(ready && signals.has(code));
        key.setAlpha(key.isEnabled() ? 1f : .5f);
        key.setOnClickListener(v -> {
            int degrees = temperature;
            if (code.equals("TEMP+")) degrees++;
            if (code.equals("TEMP-")) degrees--;
            if (degrees < 16 || degrees > 30) {
                status.setText("Khoảng nhiệt độ đặt: 16–30 °C.");
                return;
            }
            send(code, title, degrees, mode, true);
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

    private void modeRow(int first, int second) {
        LinearLayout row = new LinearLayout(this);
        panel.addView(row);
        for (int choice : new int[]{first, second}) {
            Button button = new Button(this);
            modeKeys[choice] = button;
            button.setText(MODES[choice]);
            button.setAllCaps(false);
            button.setEnabled(ready);
            button.setMinHeight(dp(50));
            row.addView(button, new LinearLayout.LayoutParams(0, -2, 1));
            button.setOnClickListener(v -> send("MODE", MODES[choice], temperature, choice, true));
        }
    }

    @Override public void onCreate(Bundle state) {
        super.onCreate(state);
        getWindow().setStatusBarColor(INK);
        ScrollView scroll = new ScrollView(this);
        scroll.setBackgroundColor(PAPER);
        panel = new LinearLayout(this);
        panel.setOrientation(LinearLayout.VERTICAL);
        panel.setPadding(dp(20), dp(22), dp(20), dp(24));
        scroll.addView(panel);
        setContentView(scroll);
        label("Panasonic", 32, true);
        label("Điều hòa  /  CWA75C4179", 17, false);
        temperature = getPreferences(0).getInt("degrees", 24);
        mode = getPreferences(0).getInt("mode", 0);
        section("Cài đặt trên điều khiển");
        display = label("", 30, true);
        display.setTextColor(TEAL);
        refreshDisplay();
        status = label("", 15, false);
        status.setPadding(0, dp(8), 0, dp(4));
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
        section("Nguồn");
        addPowerButton();
        section("Nhiệt độ");
        pair("−  Giảm nhiệt", "TEMP-", "+  Tăng nhiệt", "TEMP+");
        section("Chế độ");
        modeRow(2, 0);
        modeRow(1, 3);
        refreshDisplay();
        section("Luồng gió");
        pair("Tốc độ quạt", "FAN SPD", null, null);
        pair("Cánh gió lên", "AIR SWG UP", "Cánh gió xuống", "AIR SWG DWN");
        section("Tiện ích");
        pair("ECONAVI", "ECONAVI", "Auto Comfort", "AUTO/COMFORT");
        pair("Nano-G", "NANO-G", "Mild Dry Cool", "MILD DRY COOL");
        pair("Powerful / Quiet", "PWR QUIET", null, null);
    }
}
