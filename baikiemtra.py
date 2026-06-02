while True:
        print("""===============================================
        QUẢN LÍ NHÂN SỰ - STARF MANAGER
    ===============================================
    1. Thêm nhân viên mới
    2. Danh sách nhân viên
    3. Tìm kiếm nhân viên (theo mã)
    4. Xóa nhân viên khỏi hệ thống 
    5. Thoát chương trình
    ===============================================""")
        choice = int(input("Nhập lựa chọn từ 1-5:"))
        match choice:
            case 1:
                employee_id = input("Nhập mã nhân viên:").strip().upper()
                check = False
                for emp in employee_list:
                    if emp["employee_id"] == employee_id:
                        check = True
                        break
                if check:
                    print("Mã nhân viên đã tồn tại!")
                    continue        
                name = input("Nhập tên nhân viên:").strip()
                if name == "":
                    print("Tên nhân viên không được để trống!")
                    continue
            case 2:
                if len(employee_list) == 0:
                    print("Chưa có dữ liệu nhân sự!")    
                else:
                    for emp in employee_list:
                        print(f"Mã NV: {emp['employee_id']} | Tên: {emp['name']}") 
                
        
        
        