# Phần 1: Phân tích
# 1. Input của bài toán

# Input là danh sách các khóa học:

# courses = [
#     {
#         "id": 1,
#         "code": "PY101",
#         "name": "Python Basic",
#         "level": "beginner",
#         "price": 1500000
#     },
#     {
#         "id": 2,
#         "code": "FA101",
#         "name": "FastAPI Basic",
#         "level": "beginner",
#         "price": 2000000
#     },
#     {
#         "id": 3,
#         "code": "JS101",
#         "name": "JavaScript Basic",
#         "level": "beginner",
#         "price": 1800000
#     }
# ]
# 2. Output mong muốn

# Hệ thống cung cấp 3 API:

# GET /health: kiểm tra trạng thái hoạt động của API.
# GET /courses: trả về toàn bộ danh sách khóa học.
# GET /courses/{course_id}: trả về thông tin chi tiết của một khóa học theo ID.
# 3. Các bước xử lý
# Tạo ứng dụng FastAPI.
# Khởi tạo danh sách khóa học.
# Tạo API GET /health.
# Tạo API GET /courses.
# Tạo API GET /courses/{course_id}.
# Kiểm tra course_id.
# Nếu course_id <= 0 thì trả về lỗi.
# Nếu không tìm thấy khóa học thì trả về lỗi 404.
# Nếu tìm thấy thì trả về thông tin khóa học.
# Phần 2: Code
# from fastapi import FastAPI, HTTPException

# app = FastAPI()

# courses = [
#     {
#         "id": 1,
#         "code": "PY101",
#         "name": "Python Basic",
#         "level": "beginner",
#         "price": 1500000
#     },
#     {
#         "id": 2,
#         "code": "FA101",
#         "name": "FastAPI Basic",
#         "level": "beginner",
#         "price": 2000000
#     },
#     {
#         "id": 3,
#         "code": "JS101",
#         "name": "JavaScript Basic",
#         "level": "beginner",
#         "price": 1800000
#     }
# ]

# @app.get("/health")
# def health():
#     return {
#         "message": "API is running"
#     }

# @app.get("/courses")
# def get_courses():
#     return courses

# @app.get("/courses/{course_id}")
# def get_course(course_id: int):

#     if course_id <= 0:
#         raise HTTPException(
#             status_code=400,
#             detail="Course ID must be greater than 0"
#         )

#     for course in courses:
#         if course["id"] == course_id:
#             return course

#     raise HTTPException(
#         status_code=404,
#         detail="Course not found"
#     )
# Kết quả mong đợi
# API 1

# Request

# GET /health

# Response

# {
#     "message": "API is running"
# }
# API 2

# Request

# GET /courses

# Response

# [
#     {
#         "id": 1,
#         "code": "PY101",
#         "name": "Python Basic",
#         "level": "beginner",
#         "price": 1500000
#     },
#     {
#         "id": 2,
#         "code": "FA101",
#         "name": "FastAPI Basic",
#         "level": "beginner",
#         "price": 2000000
#     },
#     {
#         "id": 3,
#         "code": "JS101",
#         "name": "JavaScript Basic",
#         "level": "beginner",
#         "price": 1800000
#     }
# ]
# API 3

# Request

# GET /courses/1

# Response

# {
#     "id": 1,
#     "code": "PY101",
#     "name": "Python Basic",
#     "level": "beginner",
#     "price": 1500000
# }

# Nếu course_id <= 0:

# {
#     "detail": "Course ID must be greater than 0"
# }

# Nếu không tìm thấy khóa học:

# {
#     "detail": "Course not found"
# }

# Có thể kiểm tra các API bằng Swagger UI tại:

# http://127.0.0.1:8000/docs
