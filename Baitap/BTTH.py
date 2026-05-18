"""
Các bước làm : 
Khai báo các biến chứa thông tin bệnh nhân
cho người dùng nhập 
hiển thị
"""
import random
patient_name =input("Mời bạn nhập tên: ")
gender = input("Mời bạn nhập giới tính:")
birth_year = int(input("Mời bạn nhập năm sinh: "))
phone_number = input("Mời bạn nhập sđt: ")
email= input("Mời bạn nhập email: ")
initial_symptoms= input("Mời bạn nhập triệu chứng: ")
examination_cost= float(input("Nhập chi phí khám:"))

random_number = random.randint(100,999)
print("--- Thẻ bệnh nhân---")
print("BN" + str(birth_year)+ str(random_number))
print("Tên: ", patient_name)
print("giới tính: ",gender )
print("Năm sinh: ", birth_year)
print("SĐT: ", phone_number)
print("emai: ", email)
print("Triệu chứng: ", initial_symptoms)
print("Chi Phí: ", examination_cost)