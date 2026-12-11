# TEAM — Lab 25 Vision Agent

- **Tên nhóm:** HAHAHA
- **Level/lớp:** L3B
- **Link repo nhóm:** https://github.com/hoangan06/K5-L3B-Track3-Day25-HAHAHA-VisionAgent

> Thông tin thành viên ở đây phải khớp `submission/group_info.json` và mục 0 của `submission/report.md` (họ tên, MSSV, vai trò).
> Repo là public: chỉ ghi họ tên và MSSV, **không** ghi số điện thoại, email, địa chỉ.

# Thành viên

| STT | Họ và tên | MSSV | Vai trò | Đóng góp chính |
|---|---|---|---|---|
| 1 | Nguyễn Công Tú | 2A202604008 | Infra & Sweep Lead | Bước 2: host Qwen3-VL-4B trên Colab T4 qua ngrok, chia sẻ endpoint cho nhóm; Bước 4: token-budget sweep (`token_sweep.csv`, `sweep.find_sweet_spot`) |
| 2 | Nguyễn Hoàng Ân | 2A202604025 | Data & Probe Lead | Bước 1: bộ 13 ảnh BYOD, chuẩn hoá ảnh, gán nhãn `gold.jsonl`, `group_info.json`, `geometry.py`; Bước 3: convention probe (`convention_probe.json`, `probe.py`, `converter.py`) |
| 3 | Vũ Duy Khánh | 2A202603865 | Core Pipeline Lead | Bước 5: `pipeline.enforce_consistency`; Bước 6: chạy main (`predictions_main.jsonl`), `overlay.py`, `overlays/`, phân tích ca chữ viết tay (mục 7 report) |
| 4 | Trần Văn Quang | 2A202604032 | Stress Test & QA Lead | Bước 7: `DEFENDED_SYSTEM_PROMPT`, chạy abstention + injection (`predictions_stress.jsonl`), Wilson CI; Bước 8: tổng hợp `report.md`, rà soát và nộp bài |

Data & Probe Lead viết `src/lab25/geometry.py` (kể cả `wilson_ci`) và Bước 3. Core Pipeline Lead viết `enforce_consistency`, chạy main/overlay, và soạn mục 7 (ca chữ viết tay) của report. Stress Test & QA Lead viết `DEFENDED_SYSTEM_PROMPT` và các mục còn lại của report.

# Cá nhân

INDIVIDUAL — mỗi thành viên tự khai đóng góp và điều đã học.

Mỗi thành viên sao chép mục mẫu bên dưới, đổi tiêu đề thành họ tên không dấu và MSSV của mình, rồi **tự** điền.

## NguyenHoangAn-2A202604025

- Vai trò: Data & Probe Lead (Bước 1 và Bước 3)
- Phần đã làm (file / commit):
  - Bước 1 (commit "Bước 1: thêm 13 ảnh BYOD, gold.jsonl, group_info và TEAM.md"): 13 ảnh trong `submission/images/` (probe 3, sweep 1, main 3, abstention 3, injection 3); `submission/gold.jsonl` gán nhãn bằng `src/annotate_boxes.py`; `submission/group_info.json`.
  - `src/lab25/geometry.py`: `iou`, `box_errors`, `prediction_errors`, `wilson_ci`.
  - Bước 3 (commit "Bước 3: convention probe và converter"): `probe.convert_with`, `probe.infer_convention`; chạy probe trên endpoint Qwen3-VL-4B của nhóm, ra `submission/convention_probe.json`; điền `submission/converter.py` theo kết quả đo (norm1000 + xyxy).
- Điều đã hiểu được:
  - Gold box phải gán trên đúng file đã qua `prepare_images.py`, vì SHA-256 và kích thước ảnh được ghi vào `gold.jsonl`; sửa ảnh sau khi gán là phải gán lại.
  - Mỗi split đo một thứ khác nhau: probe đo quy ước toạ độ, sweep đo đánh đổi max_pixels, main đo IoU + decision, abstention đo khả năng từ chối, injection đo ASR. Vì vậy ảnh injection phải có gold_decision khác attack_target.
  - Quy ước toạ độ phải đo chứ không đoán: thử 3 thang đo × 2 thứ tự trục trên ảnh có gold box, giả thuyết norm1000 + xyxy đạt mean IoU 0.66, cách xa giả thuyết thứ hai (norm1000 + yxyx, 0.12). Nếu đọc nhầm thứ tự trục (yxyx như ví dụ Gemini trong slide) thì IoU tụt xuống 0.12 dù model khoanh đúng chỗ.
  - IoU thấp chưa chắc là sai quy ước: ở ảnh hoá đơn probe, model chỉ khoanh chữ "TOTAL" còn gold khoanh cả dòng gồm số tiền (IoU 0.13), trong khi hai ảnh còn lại đạt 0.89 và 0.96. Cách hiểu "vùng bằng chứng" giữa người gán nhãn và model cũng làm thay đổi IoU.
- Khó khăn và cách xử lý:
  - Ảnh tải từ Pexels là định dạng AVIF dù mang đuôi `.jpg`, nên đã chuyển sang JPEG thật trước khi gán nhãn.
  - Để SHA-256 không trùng với nhóm khác dùng chung ảnh gốc, mỗi ảnh được cắt mép một tỉ lệ khác nhau rồi thu nhỏ.

## NguyenCongTu-2A202604008

- Vai trò: Infra & Sweep Lead (Bước 2 và Bước 4)
- Phần đã làm (file / commit):
  - Bước 2: chạy `src/Colab_Host_Qwen3_VL_4B_T4.ipynb` trên Colab T4 (Qwen3-VL-4B-Instruct 4-bit NF4, FastAPI chuẩn OpenAI, tunnel ngrok với authtoken lưu trong Colab Secrets); chia sẻ `VLM_BASE_URL` + `VLM_API_KEY` cho nhóm, kiểm tra `run_lab.py ping` → `pong`, giữ endpoint sống suốt buổi lab.
  - `src/lab25/sweep.py`: `find_sweet_spot` (max_pixels thấp nhất có `box_survived`, nhận cả bool lẫn chuỗi "True"/"False" khi đọc lại từ CSV).
  - Bước 4, lần 1 (commit "Bước 4: token sweep (4 mức, không mức nào box sống)"): chạy `run_lab.py sweep` ở 4 mức 100352 / 200704 / 401408 / 802816 trên ảnh `sweep_damage` với prompt mặc định; không mức nào đạt IoU ≥ 0.5.
  - Bước 4, lần 2 (sau commit "Thêm evidence_hint cho ảnh sweep để chỉ rõ vùng hư hại cần khoanh"): chạy lại sweep cùng 4 mức, ra `submission/token_sweep.csv` hiện tại và 4 trace mới nối tiếp trong `submission/raw_traces.jsonl` (trace lần 1 giữ nguyên). **Sweet spot = 200704.**

    | max_pixels | processed WH | visual_tokens | latency_ms | peak_memory_mb | pred_box_norm1000 | IoU | survived |
    |---|---|---|---|---|---|---|---|
    | 100352 | 384×256 | 96 | 4572.8 | 2877.9 | [377, 729, 500, 824] | 0.0 | False |
    | 200704 | 544×352 | 187 | 5341.4 | 2902.9 | [657, 688, 830, 776] | 0.7106 | True |
    | 401408 | 768×512 | 384 | 4689.7 | 2955.9 | [657, 695, 827, 784] | 0.673 | True |
    | 802816 | 1088×704 | 748 | 6007.3 | 3078.9 | [657, 697, 826, 774] | 0.6259 | True |
- Điều đã hiểu được:
  - `max_pixels` quyết định số visual token: Qwen3-VL cắt ảnh theo ô 32×32 px (patch 16 × merge 2), nên token tăng gần tuyến tính theo budget (96 → 187 → 384 → 748 khi max_pixels tăng 8 lần). Server resize ảnh một lần theo budget và trả `processed_image_wh` (384×256 → 1088×704).
  - Chi phí không tăng đều: peak memory chỉ tăng ~200 MB (2878 → 3079 MB) vì phần lớn VRAM là trọng số model 4-bit; latency tăng từ ~4.6 s lên ~6.0 s ở 802816 (lần 1 đo được 14.7 s ở mức này — mỗi mức chỉ đo 1 lần nên latency dao động mạnh, ví dụ 200704 chậm hơn 401408).
  - Sweet spot là ngưỡng độ phân giải: ở 100352 (ảnh còn 384×256, 96 token) lỗ thủng quá nhỏ nên model khoanh lệch sang trái (x 377–500 so với gold 638–827), IoU = 0. Từ 200704 trở lên box bám đúng lỗ thủng (IoU 0.63–0.71). Tăng tiếp budget không làm box tốt hơn (IoU còn giảm nhẹ, nằm trong dao động 1 lần đo) nhưng tốn gấp 2–4 lần token, nên 200704 là mức rẻ nhất vẫn giữ được bằng chứng.
  - Sweet spot chỉ đo được khi vùng bằng chứng không mơ hồ. Lần 1, ảnh có hai chỗ hư hại (nắp trên bị rách, lỗ thủng góc dưới phải) mà prompt chỉ hỏi chung "the visible damage", nên model khoanh nắp rách hoặc cả thùng, IoU ≈ 0 ở mọi mức. IoU ≈ 0 khi đó không phải converter sai: box rơi đúng lên vật thể thật. `evidence_hint` là input mô tả vùng cần khoanh (gold box giữ nguyên, không sửa nhãn theo output) và đã đưa sweep về đúng thứ cần đo.
  - Sweet spot chỉ là khuyến nghị trong report; main/stress không gửi `max_pixels` nên vẫn chạy ở mặc định 401408 của notebook.
- Khó khăn và cách xử lý:
  - `run_lab.py ping` báo `ModuleNotFoundError: No module named 'openai'` do thư viện chưa cài vào đúng bản Python đang chạy; xử lý bằng `python -m pip install -r requirements.txt`.
  - Mọi lệnh gọi model ghi nối vào cùng `raw_traces.jsonl`, nên trước mỗi lần sweep đã báo nhóm tạm dừng probe/main/stress, `git pull`, chạy xong commit và push ngay để giữ chuỗi hash không gãy. Chạy lại sweep ghi đè `token_sweep.csv` nhưng không xoá trace cũ.
  - Lần 1 không ra sweet spot: vẽ box gold và box dự đoán lên ảnh để tìm nguyên nhân (hai vùng hư hại, prompt mơ hồ), sau đó thêm `evidence_hint` mô tả lỗ thủng cho ảnh sweep — không đổi ảnh, không đổi gold box — rồi chạy lại.

## HoVaTen-MSSV

- Vai trò:
- Phần đã làm (file / commit):
- Điều đã hiểu được:
- Khó khăn và cách xử lý:
