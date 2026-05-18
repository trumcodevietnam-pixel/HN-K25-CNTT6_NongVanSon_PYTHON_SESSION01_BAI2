# (1) PHÂN TÍCH LỖI
# - Đặc điểm hàm input(): Mặc định luôn trả về kiểu chuỗi ký tự (string - str), 
#   dù ta có nhập vào là số 65.5 đi chăng nữa.
# - Nguyên nhân lỗi: Code cũ không ép kiểu nên biến 'weight' bị lưu sai thành dạng chữ. 
#   Hậu quả là hệ thống không thể dùng nó để làm các phép toán tính BMI về sau.
# - Cách sửa: Dùng hàm float() bọc bên ngoài input() để ép dữ liệu về đúng dạng số thực.
# - Giải pháp kỹ thuật: Sử dụng kỹ thuật Ép kiểu (Type Casting) bằng hàm float(). 
# Hàm này đóng vai trò như một "máy lọc", chuyển đổi văn bản sang số thực để hệ thống có 
# thể thực hiện các phép tính logic và thống kê sau này.
# (2) MÃ NGUỒN ĐÃ SỬA LỖI

# --- HỆ THỐNG NHẬP CHỈ SỐ SINH TỒN ---
name_patient = input("Nhập tên bệnh nhân : ")

# Đã sửa: Áp dụng ép kiểu dữ liệu từ chuỗi sang số thực
weight = float(input("Nhập cân nặng bệnh nhân : "))

print(" KIỂM TRA DỮ LIỆU LƯU TRỮ")
print("Bệnh nhân : ", name_patient)
print("Cân nặng đã nhập : ", weight)

print("cảnh baos - Kiểu dữ liệu đang lưu là : ", type(weight))