# Driving School Training Center Admin (Python + Google Sheets)

Ứng dụng mẫu quản trị trung tâm đào tạo lái xe sử dụng Python và Google Sheets làm CSDL. Thiết kế này bám theo logic tổng quát trong sơ đồ bạn cung cấp: tiếp nhận dữ liệu, quản lý khóa học/giáo viên/xe, sát hạch, theo dõi tài chính và báo cáo.

## Kiến trúc tổng quan

- **Google Sheets** đóng vai trò CSDL (mỗi sheet/tab là một bảng dữ liệu).
- **Python Services** xử lý nghiệp vụ (tiếp nhận, điều phối học viên, lịch học, sát hạch, thanh toán).
- **CLI** là ví dụ thao tác nhanh (có thể mở rộng sang web/desktop).

## Cài đặt

```bash
python -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
```

## Thiết lập Google Sheets

1. Tạo Google Service Account và tải file JSON credentials.
2. Chia sẻ file Google Sheet cho email service account.
3. Tạo các sheet/tab theo cấu hình `SHEET_TABS` trong `training_center/config.py`.

## Biến môi trường

```bash
export GOOGLE_SHEETS_CREDENTIALS=/path/to/credentials.json
export GOOGLE_SHEETS_SPREADSHEET_ID=your_spreadsheet_id
```

## Ví dụ chạy

```bash
python -m training_center.app bootstrap
python -m training_center.app add-student --name "Nguyen Van A" --phone "0909..."
python -m training_center.app create-course --code B2-2024-01 --name "B2 cơ bản"
python -m training_center.app enroll --student-id STU-0001 --course-code B2-2024-01
python -m training_center.app record-exam --student-id STU-0001 --result pass
python -m training_center.app report
```

## Gợi ý mở rộng

- Web UI bằng Flask/Django.
- Tự động hóa đồng bộ dữ liệu từ Excel/CSV.
- Dashboard BI (Metabase/Looker Studio) kết nối Google Sheets.

## Lưu ý

Đây là bộ khung tham khảo để bắt đầu hiện thực hóa logic vận hành. Bạn có thể tùy biến thêm workflow chi tiết theo quy trình nội bộ.
