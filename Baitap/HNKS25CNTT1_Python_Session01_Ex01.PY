"""
Trace code:
Nhập: name = "Nguyễn Văn A", age = 25, symptom = "Đau đầu"
In ra nhưng gán nhầm biến khi print → lấy sai giá trị cho từng dòng.
Vì sao không crash nhưng sai:
Python chỉ kiểm tra cú pháp, không kiểm tra đúng/sai logic.
Nguyên nhân lỗi logic:
Gọi sai biến khi in kết quả (nhầm giữa name, age, symptom).
"""
print("---HỆ THỐNG TIẾP NHẬN BỆNH NHÂN ---");
name_patient= input("Nhập tên bệnh nhân: ");
age = int(input("Mời bạn nhập tuổi: "));
symptom= input("Mời bạn nhập triệu chứng bệnh: ")
print("-- PHIẾU KHÁM BỆNH--")
print("Tên bệnh nhân: ", name_patient)
print("Tuổi: ", age)
print("Triệu chứng: ", symptom)