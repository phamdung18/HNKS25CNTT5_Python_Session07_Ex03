'''input
Dữ liệu đầu vào là chuỗi raw_data = " eMP-001; nguyen van a ;0987654321;sale | Emp-002; Tran Thi B; 0912-345-678 ; mkt | EMP-003 ; le van C ; 0988abc123 ; IT "
output
Output
Chức năng 1
Hiển thị toàn bộ chuỗi dữ liệu gốc

Chức năng 2
Hiển thị báo cáo đã chuẩn hóa

chức năng 3 
Nếu tìm thấy thì hiển thị thông tin
Nếu không tìm thấy in ra không tìm thấy nhân viên'''

'''giải pháp
để tách tách danh sách nhân viên dùng raw_data.split("|") để mỗi nhân viên sẽ là một chuỗi riêng.
để tách thông tin từng nhân viên dùng employee.split(";")
Chuẩn hóa dữ liệu
ID: employee_id.strip().upper()
Họ tên: full_name.strip().title()
Phòng ban: department.strip().upper()
Số điện thoại kiểm tra bằng .isdigit()
Tìm kiếm nhân viên chuẩn hóa dữ liệu người dùng nhập search_id = input().strip().upper()=>so sánh với ID đã chuẩn hóa.'''

raw_data = " eMP-001; nguyen van a ;0987654321;sale | Emp-002; Tran Thi B; 0912-345-678 ; mkt | EMP-003 ; le van C ; 0988abc123 ; IT "

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ NHÂN SỰ =====")
    print("1. Hiển thị chuỗi dữ liệu gốc")
    print("2. Chuẩn hóa dữ liệu và in báo cáo")
    print("3. Tìm kiếm nhân viên theo mã ID")
    print("4. Thoát chương trình")
    choice = input("Nhập lựa chọn của bạn (1-4): ").strip()
    if choice == "1":
        print("\nDữ liệu gốc:")
        print(raw_data)
        
    elif choice == "2":
        employee_list = raw_data.split("|")
        print("\n{:<10} {:<20} {:<20} {:<10}".format(
            "ID", "HỌ TÊN", "SỐ ĐIỆN THOẠI", "PHÒNG BAN"
        ))
        print("-" * 65)
        for employee in employee_list:
            employee_info = employee.split(";")
            employee_id = employee_info[0].strip().upper()
            full_name = employee_info[1].strip().title()
            phone_number = employee_info[2].strip().replace("-", "")
            department = employee_info[3].strip().upper()
            if phone_number.isdigit():
                phone_display = "******" + phone_number[-4:]
            else:
                phone_display = "Invalid Format"
            print("{:<10} {:<20} {:<20} {:<10}".format(
                employee_id,
                full_name,
                phone_display,
                department
            ))
            
    elif choice == "3":
        search_id = input("Nhập mã nhân viên cần tìm: ").strip().upper()
        employee_list = raw_data.split("|")
        found = False
        for employee in employee_list:
            employee_info = employee.split(";")
            employee_id = employee_info[0].strip().upper()
            full_name = employee_info[1].strip().title()
            phone_number = employee_info[2].strip().replace("-", "")
            department = employee_info[3].strip().upper()
            if phone_number.isdigit():
                phone_display = "******" + phone_number[-4:]
            else:
                phone_display = "Invalid Format"
            if employee_id == search_id:
                print("\nĐã tìm thấy nhân viên:")
                print(f"ID: {employee_id}")
                print(f"Tên: {full_name}")
                print(f"SĐT: {phone_display}")
                print(f"Phòng ban: {department}")
                found = True
                break
        if not found:
            print("\nKhông tìm thấy nhân viên")
            
    elif choice == "4":
        print("\nThoát chương trình")
        break
    else:
        print("\nLựa chọn không hợp lệ, vui lòng nhập lại!")