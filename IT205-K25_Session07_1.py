student_name = "  nguYEn vAn a  "
student_code = "  rk-001-python  "
email = "  Student01@GMAIL.COM  "

student_name = student_name.strip().title()
student_code = student_code.strip().upper()
email = email.strip().lower()

print("Họ tên:", student_name)
print("Mã học viên:", student_code)
print("Email:", email)

# Lý do kết quả sai: Các phương thức .strip(), .title(), .upper(), .lower() 
# chỉ tạo ra và trả về một chuỗi mới chứ không sửa trực tiếp chuỗi gốc

# Giải pháp: Cần gán lại kết quả xử lý vào biến