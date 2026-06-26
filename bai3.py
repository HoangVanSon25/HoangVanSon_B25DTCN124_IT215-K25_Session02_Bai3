# Phần 1: Báo cáo phân tích
# Trình bày ngắn gọn các nội dung sau:

# Input của bài toán là gì?
#   +Danh Sách sinh viên
# Output mong muốn là gì?
#   +Danh sách sinh viên có trạng thái status == "active"(đang học)
# Điều kiện nào dùng để xác định sinh viên đang học?
#   + status == "active"
# Các bước xử lý API GET /students/active.
# Bước 1: import thư viện FASTAPI
# Bước 2: tạo đối tượng từ class FASTAPI(app = FASTAPI())
# Bước 3: Sử dụng Decorator @app.get("/students/active")
# Bước 4: Viết hàm trả về kết quả sinh viên có status == "active"

# Phần 2: code

from fastapi import FastAPI
app = FastAPI()
students = [
    {"id": 1, "name": "An", "status": "active"},
    {"id": 2, "name": "Binh", "status": "inactive"},
    {"id": 3, "name": "Cuong", "status": "active"},
    {"id": 4, "name": "Dung", "status": "pending"}
]


@app.get("/students/active")
def display_student():
    active_studen = [
        studen for studen in students if studen["status"] == "active"]
    if active_studen:
        return {
            "message": "Danh sách sinh viên đang học",
            "data": [
                active_studen
            ]
        }
    else:
        return {
            "message": "Không có sinh viên đang học",
            "data": []
        }
