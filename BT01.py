""" 
    Phân tích lỗi
    Trace luồng xử lý: Client gửi request GET /getStudents - FastAPI gọi hàm get_students() - FastAPI gửi kết quả về cho frontend dưới dạng string
    Vì sao không nên trả về String?
    Trả về string khiến frontend chỉ nhận được một chuỗi văn bản, không thể sử dụng các thao tác như map(), filter(), forEach()
    Lỗi trong thiết kế REST Endpoint
    Endpoint /getStudents chưa đúng chuẩn REST vì
    Dùng động từ get
    Đặt tên theo CamelCase
    Không biểu diễn tài nguyên
 """

from fastapi import FastAPI

app = FastAPI()

students = ["An","Binh","Cuong"]
@app.get("/students")
def get_students():
    return students