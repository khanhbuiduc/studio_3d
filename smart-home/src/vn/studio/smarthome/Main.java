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
            try {
                JSONArray pattern = signals.getJSONArray(code);
                int[] pulses = new int[pattern.length()];
                for (int i = 0; i < pulses.length; i++) pulses[i] = pattern.getInt(i);
                ir.transmit(38000, pulses);
                status.setText("Đã gửi · " + title);
            } catch (Exception e) {
                status.setText("Phát lệnh thất bại. Hãy thử lại.");
            }
        });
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
        pair("Bật", "POWER_ON", "Tắt", "Off");
        section("Nhiệt độ");
        pair("−  Giảm nhiệt", "TEMP-", "+  Tăng nhiệt", "TEMP+");
        section("Chế độ và luồng gió");
        pair("Chế độ", "MODE", "Tốc độ quạt", "FAN SPD");
        pair("Cánh gió lên", "AIR SWG UP", "Cánh gió xuống", "AIR SWG DWN");
        section("Tiện ích");
        pair("ECONAVI", "ECONAVI", "Auto Comfort", "AUTO/COMFORT");
        pair("Nano-G", "NANO-G", "Mild Dry Cool", "MILD DRY COOL");
        pair("Powerful / Quiet", "PWR QUIET", null, null);
    }
}
