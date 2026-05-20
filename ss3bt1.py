print("--- PHẦN MỀM TÍNH TỔNG QUỸ LƯƠNG ---")

# Khởi tạo biến tổng ngân sách
total_budget = 0

# Vòng lặp nhập lương cho 3 nhân viên
for employee_number in range(1, 4):

    print("Đang xử lý nhân viên số", employee_number)

    # Nhập mức lương
    salary = int(input("Nhập mức lương (VND): "))

    # Cộng dồn lương vào tổng quỹ
    total_budget = total_budget + salary

# In kết quả cuối cùng
print("\n--- KẾT QUẢ ---")
print("TỔNG QUỸ LƯƠNG CẦN CHUẨN BỊ LÀ:", total_budget, "VND")


#Nguyên nhân lỗi
#Đặt biến total_budget = 0 sai vị trí.
#Biến bị reset mỗi lần lặp.
#Cách sửa
#Khởi tạo biến tổng bên ngoài vòng lặp.
#Dùng phép cộng dồn:
#total_budget = total_budget + salary