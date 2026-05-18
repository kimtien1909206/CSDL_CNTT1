"""
input :
    nhập vào tên bệnh nhân
    nhập mã bệnh nhân
    nhập khoa chỉ định
output:
    Bệnh nhân:.....
    Mã BA:.....
    chuyển tới:....
kiểu dữ liệu của name_patient và medical_clinic là str, id_patient là int

"""
name_patient= input("Họ và tên bệnh nhân: ")
id_patient= int(input("Mã bệnh án: "))
medical_clinic= input("Khoa/Phòng khám chỉ định: ")
code_patient = "BN"+ str(id_patient)
print(f"Bệnh nhân: {name_patient} - Mã BA: {code_patient} - Chuyển tới: {medical_clinic}")