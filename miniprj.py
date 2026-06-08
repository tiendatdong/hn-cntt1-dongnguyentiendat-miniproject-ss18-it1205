products = [
    {'id': 'P01', 'name': 'Coca Cola', 'price': 15000},
    {'id': 'P02', 'name': 'Bánh mì', 'price': 20000}
]
def display_products():
    print("Danh sách sản phẩm")
    if not products : 
        print("Cửa hàng hiện chưa có sản phẩm nào!")
    else:
        for i in products:
            print(f"{i['id']} | {i['name']} | {i['price']}")
def add_products():
    print("Thêm sản phẩm mới")
    while True:
        new_id = input("Nhập mã sản phẩm mới: ").strip().upper()
        if new_id.isdigit(): 
            print("Mã sản phẩm không phải số")
        elif new_id == "":
            print("Mã sản phẩm không được để trống")
        else:
            break
    while True: 
        new_name = input("Nhập tên sản phẩm mới: ").strip().title()
        if new_name.isdigit():
            print("Tên sản phẩm phải là chữ, không phải số")
        elif new_name == "":
            print("Tên sản phẩm không được để trống")
        else:
            break
    while True: 
        new_price = int(input("Nhập giá sản phẩm mới: "))
        if new_price < 0:
            print("Giá sản phẩm không được âm")
        else:
            break
    new_product = {'id': new_id, 'name': new_name, 'price': new_price}
    products.append(new_product)
    print(f"Sản phẩm [{new_id}] đã được thêm thành công!")
def update_price():
    print("Cập nhật giá sản phẩm theo ID")
    while True:
        update_id = input("Nhập mã sản phẩm cần sửa giá: ").strip().upper()
        if update_id.isdigit():
            print("Mã sản phẩm không phải số")
        elif update_id == "":
            print("Mã sản phẩm không được để trống")
        else:
            break
    while True:
        new_price = int(input("Nhập giá mới cho sản phẩm: "))
        if new_price < 0:
            print("Giá sản phẩm không được âm")
        else:
            break
    for product in products:
        if product['id'] == update_id:
            old_price = product['price']
            product['price'] = new_price
            print(f"Cập nhật giá từ {old_price} thành {new_price}!")
            break
    else:
        print(f"Không tìm thấy sản phẩm với mã [{update_id}]!")
while True:
        print("==============================================")
        print("        QUẢN LÝ CỬA HÀNG - MINI STORE         ")
        print("==============================================")
        print("1. Xem danh sách sản phẩm hiện có")
        print("2. Thêm mới một sản phẩm")
        print("3. Cập nhật giá sản phẩm theo ID")
        print("4. Thoát chương trình")
        choice = input("Nhập lựa chọn của bạn (1-4): ")
        if choice == '1':
            display_products()
        elif choice == '2':
            add_products()
        elif choice == '3':
            update_price()
        elif choice == '4':
            print("Thoát chương trình....")
            break
        else:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại")