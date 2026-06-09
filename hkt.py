products = [
    {
        "id": "HD001",
        "name": "Ban phim Co Corsair",
        "price": 1800000,
        "quantity": 2,
        "discount": 200000,
        "amount": 3740000,
        "evaluate": "Lớn"
    }
]

def display_products(list_products):
    if list_products == []:
        print("DANH SÁCH HÓA ĐƠN TRỐNG")
    else:
        print("DANH SÁCH HÓA ĐƠN")
        for index, value in enumerate(list_products, start=1):
            print(f"{index}. Mã định danh: {value["id"]:<5} | "
                f"Tên sản phẩm mua chính: {value["name"]:<20} | "
                f"Đơn giá sản phẩm (VNĐ): {value["price"]:<8} | "
                f"Số lượng sản phẩm mua: {value["quantity"]:<5} | "
                f"Số tiền giảm giá(Voycher): {value["discount"]:<8} | "
                f"Tổng tiền thực thanh toán: {value["amount"]:<8} | "
                f"Phân loại giá trị hóa đơn: {value["evaluate"]}"
                )
            print("-" * 250)

def hollow_check(check):
    if check.strip() == "":
        print("Không để trống")
        return True

def number_check(check):
    if not check.isdigit():
        print("Giá trị không hợp lệ")
        return True
    
def evaluate_price(total_amount):
    value = ""
    if total_amount >= 15000000:
        value = "Cao cấp"
    elif total_amount >= 5000000 and total_amount < 15000000:
        value = "Lớn"
    elif total_amount >= 1000000 and total_amount < 5000000:
        value = "Vừa"
    else:
        value = "Nhỏ"
    return value


def add_products(list_products):
    new_list = {}
    while True:
        new_list["id"] = input("Nhập mã hóa đơn mới: ").strip().upper()
        if hollow_check(new_list["id"]):
            continue
        for i in list_products:
            if i["id"] == new_list["id"]:
                print("Mã hóa đơn đã tồn tại!")
            continue
        break   

    while True:
        new_list["name"] = input("Nhập tên sản phẩm: ").strip()
        if hollow_check(new_list["name"]):
            continue
        break
    
    while True:
        new_list["price"] = input("Nhập giá sản phẩm: ")
        if hollow_check(new_list["price"]):
            continue
        if number_check(new_list["price"]):
            continue
        new_list["price"] = int(new_list["price"])
        if new_list["price"] < 0:
            print("Giá trị không hợp lệ")
            continue
        break

    while True:
        new_list["quantity"] = input("Nhập số lượng sản phẩm: ")
        if hollow_check(new_list["quantity"]):
            continue
        if number_check(new_list["quantity"]):
            continue
        new_list["quantity"] = int(new_list["quantity"])
        if new_list["quantity"] <= 0:
            print("Giá trị không hợp lệ")
            continue
        break

    while True:
        new_list["discount"] = input("Nhập số tiền giảm giá: ")
        if hollow_check(new_list["discount"]):
            continue
        if number_check(new_list["discount"]):
            continue
        new_list["discount"] = int(new_list["discount"])
        if new_list["discount"] < 0 or new_list["discount"] > (new_list["price"] * new_list["quantity"]):
            print("Giá trị không hợp lệ")
            continue
        break

    new_list["amount"] = round((((new_list["price"] * new_list["quantity"]) - new_list["discount"]) * 1.1),2)
    new_list["evaluate"] = evaluate_price(new_list["amount"])

    list_products.append(new_list)
    print("Thêm hóa đơn thành công")

def update_products(list_products):
    update_list = {}
    while True:
        id = input("Nhập mã hóa đơn cần cập nhật: ").strip().upper()
        if hollow_check(id):
            continue
        break

    for i in list_products:
        if id == i["id"]:
            while True:
                update_list["name"] = input("Nhập tên sản phẩm: ").strip()
                if hollow_check(update_list["name"]):
                    continue
                break
            
            while True:
                update_list["price"] = input("Nhập giá sản phẩm: ")
                if hollow_check(update_list["price"]):
                    continue
                if number_check(update_list["price"]):
                    continue
                update_list["price"] = int(update_list["price"])
                if update_list["price"] < 0:
                    print("Giá trị không hợp lệ")
                    continue
                break

            while True:
                update_list["quantity"] = input("Nhập số lượng sản phẩm: ")
                if hollow_check(update_list["quantity"]):
                    continue
                if number_check(update_list["quantity"]):
                    continue
                update_list["quantity"] = int(update_list["quantity"])
                if update_list["quantity"] <= 0:
                    print("Giá trị không hợp lệ")
                    continue
                break

            while True:
                update_list["discount"] = input("Nhập số tiền giảm giá: ")
                if hollow_check(update_list["discount"]):
                    continue
                if number_check(update_list["discount"]):
                    continue
                update_list["discount"] = int(update_list["discount"])
                if update_list["discount"] < 0 or update_list["discount"] > (update_list["price"] * update_list["quantity"]):
                    print("Giá trị không hợp lệ")
                    continue
                break   

            update_list["amount"] = round((((update_list["price"] * update_list["quantity"]) - update_list["discount"]) * 1.1),2)
            update_list["evaluate"] = evaluate_price(update_list["amount"])
            i.update(update_list)
            print("Cập nhật sản phẩm thành công")
            break
    else:
        print("Không tìm thấy sản phẩm")

def delete_products(list_products):
    if list_products == []:
        print("DANH SÁCH HÓA ĐƠN ĐANG TRỐNG KHÔNG THỂ XÓA")
        return
    
    while True:
        id = input("Nhập mã hóa đơn cần xóa: ").strip().upper()
        if hollow_check(id):
            continue
        break
    for i in list_products:
        if id == i["id"]:
            check = input("Bạn có muốn xóa hóa đơn này không? (Y/N)").strip().upper()
            if check == "N":
                print("Không xóa hóa đơn")
            elif check == "Y":
                list_products.remove(i)
                print("Đã xóa hóa đơn")
            else:
                print("Lựa chọn không hợp lệ. Không tiến hành xóa!")
            break
    else:
        print("Không tìm thấy hóa đơn")

def find_by_index(fine_value):
    key = input("Nhập mã hóa đơn cần tìm kiếm: ").strip().upper()
    for value in fine_value:
        if key == value["id"]:
            print("\nĐã tìm thấy hóa đơn\n")
            print(f"Mã định danh: {value["id"]:<5} | "
              f"Tên sản phẩm mua chính: {value["name"]:<20} | "
              f"Đơn giá sản phẩm (VNĐ): {value["price"]:<8} | "
              f"Số lượng sản phẩm mua: {value["quantity"]:<5} | "
              f"Số tiền giảm giá(Voycher): {value["discount"]:<8} | "
              f"Tổng tiền thực thanh toán: {value["amount"]:<8} | "
              f"Phân loại giá trị hóa đơn: {value["evaluate"]}"
            )
            print("-" * 250)
            break
    else:
        print("Không tìm thấy hóa đơn")
            
def find_by_name(fine_value):
    key = input("Nhập tên sản phẩm cần tìm kiếm: ").strip().lower()
    for value in fine_value:
        if key in value["name"].lower():
            print("\nĐã tìm thấy hóa đơn\n")
            print(f"Mã định danh: {value["id"]:<5} | "
              f"Tên sản phẩm mua chính: {value["name"]:<20} | "
              f"Đơn giá sản phẩm (VNĐ): {value["price"]:<8} | "
              f"Số lượng sản phẩm mua: {value["quantity"]:<5} | "
              f"Số tiền giảm giá(Voycher): {value["discount"]:<8} | "
              f"Tổng tiền thực thanh toán: {value["amount"]:<8} | "
              f"Phân loại giá trị hóa đơn: {value["evaluate"]}"
            )
            print("-" * 250)
        break
    else:
        print("Không tìm thấy hóa đơn")

def find_products(list_products):
    while True:
        choice = input("""
1. Tìm kiếm theo Mã HĐ
2. Tìm gần đúng theo Tên sản phẩm
3. Quay lại menu
""")
        if not choice.isdigit():
            print("Lựa chọn không hợp lệ")
            continue
        choice = int(choice)
        match choice:
            case 1:
                find_by_index(list_products)
            case 2:
                find_by_name(list_products)
            case 3:
                break
            case _:
                print("Lựa chọn không hợp lệ")

def evaluate_products(list_products):
    a = 0
    b = 0
    c = 0
    d = 0
    for i in list_products:
        if i["evaluate"] == "Cao cấp":
            a += 1
        elif i["evaluate"] == "Lớn":
            b += 1
        elif i["evaluate"] == "Vừa":
            c += 1
        else:
            d += 1
    
    print(f"Số lượng hóa đơn thuộc các nhóm: \n"
          f"Cao cấp: {a}\n"
          f"Lớn: {b}\n"
          f"Vừa: {c}\n"
          f"Nhỏ: {d}\n"
        )

while True:
    choice = input("""
=== QUẢN LÝ DANH SÁCH HÓA ĐƠN ===
1. Hiển thị danh sách hóa đơn
2. Lập hóa đơn mới tại quầy
3. Cập nhật thông tin hóa đơn
4. Hủy hóa đơn lỗi
5. Tìm kiếm hóa đơn
6. Thống kê phân loại doanh thu
7. Thoát chương trình
=================================
Mời nhập lựa chọn:     
""")
    
    if not choice.isdigit():
        print("Lựa chọn không hợp lệ!")
        continue

    choice = int(choice)
    match choice:
        case 1:
            display_products(products)
        case 2:
            add_products(products)
        case 3:
            update_products(products)
        case 4:
            delete_products(products)
        case 5:
            find_products(products)
        case 6:
            evaluate_products(products)
        case 7:
            print("Thoát chương trình")
            break
        case _:
            print("Lựa chọn không hợp lệ")
