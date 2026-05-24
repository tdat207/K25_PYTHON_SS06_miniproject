laptop = 0
phone = 0
tablet = 0

while True:
    print("\n=== HỆ THỐNG QUẢN LÝ KHO ===")
    print("1. Xem báo cáo tồn kho")
    print("2. Nhập kho")
    print("3. Xuất kho")
    print("4. Cảnh báo hàng tồn kho thấp")
    print("5. Thoát chương trình")
    
    choice = int(input("Nhập lựa chọn (1-5): "))
    
    if choice == 5:
        print("Đã thoát chương trình.")
        break
        
    elif choice == 1:
        print(f"Laptop ({laptop}): ", end="")
        for i in range(laptop): print("*", end="")
        print() 
        
        print(f"Phone ({phone}): ", end="")
        for i in range(phone): print("*", end="")
        print()
        
        print(f"Tablet ({tablet}): ", end="")
        for i in range(tablet): print("*", end="")
        print()
        
    elif choice == 2:
        item = int(input("Chọn mặt hàng (1-Laptop, 2-Phone, 3-Tablet): "))
        
        while True:
            amount = int(input("Nhập số lượng cần thêm: "))
            if amount < 0:
                print("Số lượng không hợp lệ, vui lòng nhập lại!")
            else:
                break
                
        if item == 1:
            laptop += amount
        elif item == 2:
            phone += amount
        elif item == 3:
            tablet += amount
        else:
            print("Mặt hàng không tồn tại!")
            
    elif choice == 3:
        item = int(input("Chọn mặt hàng (1-Laptop, 2-Phone, 3-Tablet): "))
        
        while True:
            amount = int(input("Nhập số lượng cần xuất: "))
            if amount < 0:
                print("Số lượng không hợp lệ, vui lòng nhập lại!")
            else:
                break
                
        if item == 1:
            if amount > laptop: print("Không đủ hàng")
            else: laptop -= amount
        elif item == 2:
            if amount > phone: print("Không đủ hàng")
            else: phone -= amount
        elif item == 3:
            if amount > tablet: print("Không đủ hàng")
            else: tablet -= amount
        else:
            print("Mặt hàng không tồn tại!")
            
    elif choice == 4:
        if laptop < 10:
            print(f"[CẢNH BÁO] Mặt hàng Laptop sắp hết (Chỉ còn {laptop} sản phẩm)")
        if phone < 10:
            print(f"[CẢNH BÁO] Mặt hàng Phone sắp hết (Chỉ còn {phone} sản phẩm)")
        if tablet < 10:
            print(f"[CẢNH BÁO] Mặt hàng Tablet sắp hết (Chỉ còn {tablet} sản phẩm)")
            
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")