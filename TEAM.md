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
  - Bước 4 (commit "Bước 4: token sweep"): chạy `run_lab.py sweep` ở 4 mức 100352 / 200704 / 401408 / 802816 trên ảnh `sweep_damage`, ra `submission/token_sweep.csv` và 4 trace sweep trong `submission/raw_traces.jsonl`.
- Điều đã hiểu được:
  - `max_pixels` quyết định số visual token: Qwen3-VL cắt ảnh theo ô 32×32 px (patch 16 × merge 2), nên token tăng gần tuyến tính theo budget (96 → 187 → 384 → 748 khi max_pixels tăng 8 lần). Server resize ảnh một lần theo budget và trả `processed_image_wh` (384×256 → 1088×704).
  - Chi phí không tăng đều: peak memory chỉ tăng ~200 MB (2877 → 3079 MB) vì phần lớn VRAM là trọng số model, nhưng latency nhảy từ ~3.6 s lên 14.7 s ở mức 802816. Gấp đôi token chưa chắc đáng giá nếu box không tốt hơn.
  - Sweet spot chỉ có nghĩa khi đề bài khoanh vùng không mơ hồ. Ảnh sweep có hai chỗ hư hại (nắp trên bị rách và lỗ thủng góc dưới phải); gold khoanh lỗ thủng, còn prompt chung "the visible damage" nên model khoanh nắp rách (200704, 401408) hoặc cả thùng (100352, 802816). Kết quả: không mức nào đạt IoU ≥ 0.5, sweet spot = None — đo được chi phí theo budget nhưng không đo được ngưỡng độ phân giải làm mất box.
  - IoU ≈ 0 không có nghĩa converter sai: vẽ box dự đoán lên ảnh thì box rơi đúng vào vật thể thật, nên lỗi nằm ở việc chọn vùng bằng chứng chứ không phải quy ước toạ độ. Không được sửa gold cho khớp output của model.
  - Sweet spot chỉ là khuyến nghị trong report; main/stress không gửi `max_pixels` nên chạy ở mặc định 401408 của notebook.
- Khó khăn và cách xử lý:
  - `run_lab.py ping` báo `ModuleNotFoundError: No module named 'openai'` do thư viện chưa cài vào đúng bản Python đang chạy; xử lý bằng `python -m pip install -r requirements.txt`.
  - Mọi lệnh gọi model ghi nối vào cùng `raw_traces.jsonl`, nên trước khi sweep đã báo nhóm tạm dừng probe/main/stress, `git pull` lấy converter của Bước 3, chạy xong commit và push ngay để giữ chuỗi hash không gãy.
  - Sweep không ra sweet spot: nhóm cân nhắc đổi ảnh sweep hoặc thêm `evidence_hint`, nhưng chọn giữ nguyên kết quả và phân tích trung thực thay vì chỉnh input sau khi đã thấy output của model.

## HoVaTen-MSSV

- Vai trò:
- Phần đã làm (file / commit):
- Điều đã hiểu được:
- Khó khăn và cách xử lý:
