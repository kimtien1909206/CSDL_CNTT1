"""
trace code:
    Chương trình gọi input()
    người dùng nhập 65.5
    py nhận dữ liệu
    gán giá trị vào biến weight
    in ra màn hình
Đặc điểm của hàm input:
    input() luôn trả về str cho dù nhập số hay chuỗi
Nguyên nhân tại sao dữ liệu nhập là số nhưng lại được lưu dưới dạng chuỗi:
    input() mặc định xử lí text từ bàn phím k tự chuyển sang int hay float
"""
print("---HỆ THỐNG NHẬP CHỈ SỐ SINH TỒN---")
name_patient= input("Nhập tên bệnh nhân: ")
weight= float(input("Nhập cân nặng của bệnh nhân: ")
)
print ("--- KIỂM TRA DỮ LIỆU LƯU TRỮ---")
print ("Bệnh nhân: ", name_patient)
print ("Cân nặng đã nhập: ",weight)

print("CẢNH BÁO - kiểu dữ liệu đang lưu là: ", type(weight))