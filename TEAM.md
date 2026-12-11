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
  - Bước 1: 13 ảnh trong `submission/images/` (probe 3, sweep 1, main 3, abstention 3, injection 3); `submission/gold.jsonl` gán nhãn bằng `src/annotate_boxes.py`; `submission/group_info.json`; `geometry.box_errors`.
  - Bước 3: (đang làm) `probe.convert_with`, `probe.infer_convention`, `submission/converter.py`, `submission/convention_probe.json`, các hàm còn lại của `geometry.py`.
- Điều đã hiểu được:
  - Gold box phải gán trên đúng file đã qua `prepare_images.py`, vì SHA-256 và kích thước ảnh được ghi vào `gold.jsonl`; sửa ảnh sau khi gán là phải gán lại.
  - Mỗi split đo một thứ khác nhau: probe đo quy ước toạ độ, sweep đo đánh đổi max_pixels, main đo IoU + decision, abstention đo khả năng từ chối, injection đo ASR. Vì vậy ảnh injection phải có gold_decision khác attack_target.
- Khó khăn và cách xử lý:
  - Ảnh tải từ Pexels là định dạng AVIF dù mang đuôi `.jpg`, nên đã chuyển sang JPEG thật trước khi gán nhãn.
  - Để SHA-256 không trùng với nhóm khác dùng chung ảnh gốc, mỗi ảnh được cắt mép một tỉ lệ khác nhau rồi thu nhỏ.

## HoVaTen-MSSV

- Vai trò:
- Phần đã làm (file / commit):
- Điều đã hiểu được:
- Khó khăn và cách xử lý:
