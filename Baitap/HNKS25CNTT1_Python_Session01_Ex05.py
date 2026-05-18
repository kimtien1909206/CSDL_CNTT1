name_patient = str(input("Họ tên: "))
id_patient = str(input("Mã bệnh nhân: "))
body_rhythm = float(input("Nhiệt độ bệnh nhân: "))
heart_rate = int(input("Nhịp tim: "))
weight = float(input("Cân nặng: "))

print("--- Phiếu Khám Bệnh ---\n"
      "Thông Tin cá nhân: \n"
      f"Tên bệnh nhân: {name_patient}\n"
      f"Mã bệnh nhân: {id_patient}\n"
      "Chỉ số sinh hiệu: \n"
      f"Nhiệt độ bệnh nhân: {body_rhythm} độ C\n"
      f"Nhịp tim: {heart_rate} nhịp/phút\n"
      f"Cân nặng: {weight} kg\n"
      )

print("--- Log hệ thống ---\n"
      f"Tên bệnh nhân: {name_patient}\n"
      f"Kiểu dữ liệu: {type(name_patient)}\n"
      f"Mã bệnh nhân: {id_patient}\n"
      f"Kiểu dữ liệu: {type(id_patient)}\n"
      f"Nhiệt độ bệnh nhân: {body_rhythm} độ C\n"
      f"Kiểu dữ liệu: {type(body_rhythm)}\n"
      f"Nhịp tim: {heart_rate} nhịp/phút\n"
      f"Kiểu dữ liệu: {type(heart_rate)}\n"
      f"Cân nặng: {weight} kg\n"
      f"Kiểu dữ liệu: {type(weight)}\n"
      )