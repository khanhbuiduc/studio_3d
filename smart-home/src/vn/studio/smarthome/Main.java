package vn.studio.smarthome;

import android.app.Activity;
import android.os.Bundle;
import android.os.Handler;
import android.hardware.ConsumerIrManager;
import android.widget.*;
import android.graphics.Typeface;
import android.content.res.ColorStateList;
import org.json.*;
import java.util.*;
import java.io.InputStream;

public class Main extends Activity {
    final Handler timer = new Handler();
    final List<JSONObject> signals = new ArrayList<>();
    ConsumerIrManager ir;
    LinearLayout panel;
    TextView hardware, heading, detail;
    Button action, stop;
    ProgressBar progress;
    int index;
    boolean scanning;

    int dp(int n) { return Math.round(n * getResources().getDisplayMetrics().density); }

    TextView label(String value, int size, int color) {
        TextView view = new TextView(this);
        view.setText(value);
        view.setTextSize(size);
        view.setTextColor(color);
        view.setPadding(0, dp(6), 0, dp(8));
        panel.addView(view);
        return view;
    }

    Button button(String value) {
        Button button = new Button(this);
        button.setText(value);
        button.setAllCaps(false);
        button.setMinHeight(dp(54));
        panel.addView(button);
        return button;
    }

    @Override public void onCreate(Bundle state) {
        super.onCreate(state);
        ScrollView scroll = new ScrollView(this);
        panel = new LinearLayout(this);
        panel.setOrientation(LinearLayout.VERTICAL);
        panel.setPadding(dp(24), dp(40), dp(24), dp(24));
        panel.setBackgroundColor(0xfff5faf8);
        scroll.setFillViewport(true);
        scroll.addView(panel);
        setContentView(scroll);
        label("Smart Home", 32, 0xff103831).setTypeface(null, Typeface.BOLD);
        hardware = label("", 16, 0xff226659);
        heading = label("Chọn thiết bị", 23, 0xff103831);
        detail = label("Hướng đầu phát của điện thoại về phía điều hòa, rồi chạm để bắt đầu dò.", 17, 0xff405850);
        progress = new ProgressBar(this, null, android.R.attr.progressBarStyleHorizontal);
        panel.addView(progress);
        progress.setVisibility(android.view.View.GONE);
        action = button("Điều hòa");
        action.setBackgroundTintList(ColorStateList.valueOf(0xff146a57));
        action.setTextColor(0xffffffff);
        stop = button("Dừng dò");
        stop.setVisibility(android.view.View.GONE);
        stop.setOnClickListener(v -> finishScan("Đã dừng dò."));
        action.setOnClickListener(v -> {
            if (scanning) {
                String model = signals.get(index).optString("model");
                getPreferences(0).edit().putString("model", model).apply();
                finishScan("Bạn đã xác nhận mã " + model + ". Lần sau ứng dụng sẽ thử mã này trước.");
            } else {
                index = 0;
                scanning = true;
                stop.setVisibility(android.view.View.VISIBLE);
                progress.setVisibility(android.view.View.VISIBLE);
                action.setText("Máy đã phản hồi");
                transmit();
            }
        });
        try {
            ir = (ConsumerIrManager)getSystemService(CONSUMER_IR_SERVICE);
            boolean available = ir != null && ir.hasIrEmitter();
            hardware.setText(available ? "Có bộ phát hồng ngoại" : "Không tìm thấy bộ phát hồng ngoại");
            if (!available) {
                detail.setText("Cần điện thoại có bộ phát hồng ngoại để dò điều hòa.");
                action.setEnabled(false);
                return;
            }
            try (InputStream data = getAssets().open("signals.json");
                 Scanner reader = new Scanner(data, "UTF-8")) {
                JSONArray library = new JSONArray(reader.useDelimiter("\\A").next());
                ConsumerIrManager.CarrierFrequencyRange[] ranges = ir.getCarrierFrequencies();
                String saved = getPreferences(0).getString("model", "");
                for (int i = 0; i < library.length(); i++) {
                    JSONObject s = library.getJSONObject(i);
                    boolean supported = ranges == null || ranges.length == 0;
                    if (ranges != null) for (ConsumerIrManager.CarrierFrequencyRange r : ranges)
                        supported |= r.getMinFrequency() <= s.getInt("hz") && s.getInt("hz") <= r.getMaxFrequency();
                    if (supported) signals.add(saved.equals(s.getString("model")) ? 0 : signals.size(), s);
                }
            }
            progress.setMax(signals.size());
            if (signals.isEmpty()) throw new IllegalStateException();
        } catch (Exception e) {
            action.setEnabled(false);
            detail.setText("Chưa có mã khả dụng cho bộ phát của điện thoại này.");
        }
    }

    void transmit() {
        if (index == signals.size()) {
            finishScan("Đã thử hết các mã. Nếu máy chưa phản hồi, hãy kiểm tra hướng phát hoặc thử lại.");
            return;
        }
        try {
            JSONObject signal = signals.get(index);
            JSONArray data = signal.getJSONArray("pulses");
            int[] pulses = new int[data.length()];
            for (int i = 0; i < pulses.length; i++) pulses[i] = data.getInt(i);
            ir.transmit(signal.getInt("hz"), pulses);
            heading.setText("Đang dò điều hòa");
            detail.setText("Mã " + (index + 1) + "/" + signals.size() + " · " + signal.getString("model") +
                "\nChạm xác nhận khi máy kêu bíp, bật hoặc tắt.");
            progress.setProgress(index + 1);
            timer.postDelayed(() -> { index++; transmit(); }, 5000);
        } catch (Exception e) {
            finishScan("Điện thoại gặp lỗi khi phát tín hiệu. Bạn có thể thử lại.");
        }
    }

    void finishScan(String message) {
        timer.removeCallbacksAndMessages(null);
        scanning = false;
        heading.setText("Điều hòa");
        detail.setText(message);
        action.setText("Dò lại điều hòa");
        stop.setVisibility(android.view.View.GONE);
        progress.setVisibility(android.view.View.GONE);
    }

    @Override protected void onPause() {
        if (scanning) finishScan("Đã dừng dò khi rời ứng dụng.");
        super.onPause();
    }
}
