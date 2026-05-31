product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 15
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 10
    }
]

while True:
    print("\n===== HỆ THỐNG QUẢN LÝ SẢN PHẨM YODY =====")
    print("1. Hiển thị danh sách sản phẩm")
    print("2. Thêm sản phẩm mới")
    print("3. Cập nhật thông tin sản phẩm")
    print("4. Xóa sản phẩm theo mã")
    print("5. Thoát chương trình")
    
    choice = input("Nhập lựa chọn của bạn: ")

    if choice == "1":
        if not product_list:
            print("Danh sách sản phẩm hiện đang trống")
        else:
            print("Danh sách sản phẩm hiện tại:")
            for index, product in enumerate(product_list, 1):
                print(f"{index}. Mã SP: {product['product_id']} | Tên: {product['product_name']} | Giá: {product['price']} | Số lượng: {product['quantity']}")

    elif choice == "2":
        p_id = input("Nhập mã sản phẩm: ").strip().upper()
        
        is_duplicate = False
        for product in product_list:
            if product["product_id"] == p_id:
                is_duplicate = True
                break
        
        if is_duplicate:
            print("Mã sản phẩm bị trùng")
        else:
            p_name = input("Nhập tên sản phẩm: ")
            p_price = input("Nhập giá sản phẩm: ")
            p_quantity = input("Nhập số lượng sản phẩm: ")
            
            if p_price.isdigit() and p_quantity.isdigit():
                price_val = int(p_price)
                qty_val = int(p_quantity)
                
                if price_val > 0 and qty_val > 0:
                    new_product = {
                        "product_id": p_id,
                        "product_name": p_name,
                        "price": price_val,
                        "quantity": qty_val
                    }
                    product_list.append(new_product)
                    print("Thêm sản phẩm thành công")
                else:
                    print("Giá/Số lượng không hợp lệ")
            else:
                print("Giá/Số lượng không hợp lệ")

    elif choice == "3":
        p_id = input("Nhập mã sản phẩm cần cập nhật: ").strip().upper()
        found = False
        for product in product_list:
            if product["product_id"] == p_id:
                new_name = input("Nhập tên sản phẩm mới: ")
                new_price = input("Nhập giá sản phẩm mới: ")
                new_qty = input("Nhập số lượng sản phẩm mới: ")
                
                if new_price.isdigit() and new_qty.isdigit():
                    price_val = int(new_price)
                    qty_val = int(new_qty)
                    if price_val > 0 and qty_val > 0:
                        product["product_name"] = new_name
                        product["price"] = price_val
                        product["quantity"] = qty_val
                        print("Cập nhật sản phẩm thành công")
                    else:
                        print("Giá/Số lượng không hợp lệ")
                else:
                    print("Giá/Số lượng không hợp lệ")
                found = True
                break
        if not found:
            print("Không tìm thấy mã sản phẩm cần cập nhật")

    elif choice == "4":
        p_id = input("Nhập mã sản phẩm cần xóa: ").strip().upper()
        found = False
        for i in range(len(product_list)):
            if product_list[i]["product_id"] == p_id:
                product_list.pop(i)
                print("Xóa sản phẩm thành công")
                found = True
                break
        if not found:
            print("Không tìm thấy mã sản phẩm cần xoá")

    elif choice == "5":
        print("Thoát chương trình")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại")