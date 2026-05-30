"""
- Dữ liệu đầu vào: Một danh sách (list) chứa các từ điển (dict). 
Mỗi từ điển đại diện cho một sản phẩm với các key: product_id (str), product_name (str), price (int), quantity (int), sold (int).
- Lựa chọn menu:
    + Input: Chuỗi nhập từ bàn phím (người dùng chọn từ 1 đến 5).
    + Output: Kích hoạt chức năng tương ứng hoặc báo lỗi nếu nhập sai.
- Chức năng 1:
    + Input: Danh sách sản phẩm hiện tại.
    + Output: Danh sách sản phẩm kèm trạng thái theo đúng định dạng hoặc thông báo trống.
- Chức năng 2 & 3:
    + Input: Mã SP (str), Số lượng (str - cần ép kiểu sang int).
    + Output: Sau khi cập nhật quantity và sold, in thông báo thành công hoặc báo lỗi dựa trên bẫy dữ liệu.
- Chức năng 4:
    + Input: Danh sách sản phẩm với các số liệu sold và price.
    + Output: Doanh thu từng món, tổng doanh thu và sản phẩm bán chạy nhất.
"""

product_list = [
    {
        "product_id": "SP001",
        "product_name": "Áo polo nam",
        "price": 299000,
        "quantity": 20,
        "sold": 5
    },
    {
        "product_id": "SP002",
        "product_name": "Quần kaki nam",
        "price": 399000,
        "quantity": 8,
        "sold": 3
    },
    {
        "product_id": "SP003",
        "product_name": "Váy công sở nữ",
        "price": 459000,
        "quantity": 3,
        "sold": 7
    }
]

while True:
    print("\n===== HỆ THỐNG VẬN HÀNH CỬA HÀNG YODY =====")
    print("1. Hiển thị danh sách sản phẩm và cảnh báo tồn kho")
    print("2. Bán sản phẩm cho khách hàng")
    print("3. Nhập thêm hàng vào kho")
    print("4. Xem báo cáo doanh thu")
    print("5. Thoát chương trình")
    choice = input("Nhập lựa chọn của bạn (1-5): ").strip()

    if choice == "1":
        if len(product_list) == 0:
            print("Danh sách sản phẩm hiện đang trống.")
        else:
            print("Danh sách sản phẩm hiện tại:")
            ord = 1
            for product in product_list:
                if product["quantity"] == 0:
                    status = "Hết hàng"
                elif product["quantity"] <= 5:
                    status = "Sắp hết hàng"
                else:
                    status = "Còn hàng"

                print(
                    f"{ord}. Mã SP: {product['product_id']} | Tên: {product['product_name']} | "
                    f"Giá: {product['price']} | Tồn kho: {product['quantity']} | "
                    f"Đã bán: {product['sold']} | Trạng thái: {status}"
                )
                ord += 1
    elif choice == "2":
        input_product_id = input("Nhập mã sản phẩm khách muốn mua: ")
        product_id = input_product_id.strip().upper()

        found = None
        for product in product_list:
            if product["product_id"] == product_id:
                found = product
                break

        if found is None:
            print("Không tìm thấy sản phẩm cần bán.")
        else:
            buy_quantity_str = input("Nhập số lượng khách mua: ").strip()

            if not buy_quantity_str.isdigit() or int(buy_quantity_str) <= 0:
                print("Số lượng mua không hợp lệ")
            else:
                buy_quantity = int(buy_quantity_str)

                if buy_quantity > found["quantity"]:
                    print("Số lượng trong kho không đủ để bán")
                else:
                    found["quantity"] -= buy_quantity
                    found["sold"] += buy_quantity

                    total_payment = buy_quantity * found["price"]
                    print("Bán sản phẩm thành công.")
                    print(f"Số tiền khách cần thanh toán: {total_payment} VND")
    elif choice == "3":
        input_product_id = input("Nhập mã sản phẩm cần nhập thêm: ")
        product_id = input_product_id.strip().upper()

        found = None
        for product in product_list:
            if product["product_id"] == product_id:
                found = product
                break

        if found is None:
            print("Không tìm thấy sản phẩm cần nhập kho.")
        else:
            add_quantity_str = input("Nhập số lượng nhập thêm: ").strip()

            if not add_quantity_str.isdigit() or int(add_quantity_str) <= 0:
                print("Số lượng nhập kho không hợp lệ")
            else:
                add_quantity = int(add_quantity_str)

                found["quantity"] += add_quantity
                print(f"Nhập kho thành công! Số lượng mới của {found['product_name']} là: {found['quantity']}")
    elif choice == "4":
        total_revenue = 0
        total_sold_all = 0
        max_sold = -1
        best_seller_name = ""

        for product in product_list:
            total_sold_all += product["sold"]

        if total_sold_all == 0:
            print("Chưa có doanh thu phát sinh.")
        else:
            print("\n===== BÁO CÁO DOANH THU CỬA HÀNG YODY =====")
            ord = 1
            for product in product_list:
                product_revenue = product["price"] * product["sold"]
                total_revenue += product_revenue

                print(f"{ord}. {product['product_name']} | Đã bán: {product['sold']} | Doanh thu: {product_revenue}")
                ord += 1

                if product["sold"] > max_sold:
                    max_sold = product["sold"]
                    best_seller_name = product["product_name"]

            print(f"\nTổng doanh thu: {total_revenue}")
            print(f"Sản phẩm bán chạy nhất: {best_seller_name}")
    elif choice == "5":
        print("Thoát chương trình.")
        break
    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")