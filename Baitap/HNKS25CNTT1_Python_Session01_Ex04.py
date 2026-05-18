id_patient= input("Nhập mã bệnh nhân: ")
body_rhythm= float(input("Nhịp độ cơ thể: "))
heart_rate= int(input("Nhịp tim: "))

print("---KẾT QUẢ CHUẨN HÓA DỮ LIỆU---")
print(f"Mã bệnh nhân: BN{id_patient}")
print(f"Nhiệt độ cơ thể:{body_rhythm} độ C")
print(f"Kiểu dữ liệu hệ thống ghi nhận: {type(body_rhythm)}")
print(f"Nhịp tim: {heart_rate} nhịp/phút")
print(f"Kiểu dữ liệu hệ thống ghi nhận: {type(heart_rate)}")
print("----------------------------------")
print("Thông báo dữ liệu hợp lệ. Màn hình Monitor đã sẵn sàng !!!")

