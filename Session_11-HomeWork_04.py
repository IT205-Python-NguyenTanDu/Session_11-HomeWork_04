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
    print()
    print("=" * 47)
    print("   HỆ THỐNG VẬN HÀNH CỬA HÀNG YODY")
    print("=" * 47)
    print("  1. Hiển thị danh sách sản phẩm và cảnh báo tồn kho")
    print("  2. Bán sản phẩm cho khách hàng")
    print("  3. Nhập thêm hàng vào kho")
    print("  4. Xem báo cáo doanh thu")
    print("  5. Thoát chương trình")
    print("=" * 47)

    choice = input("Nhập lựa chọn của bạn (1-5): ").strip()
    print()

    match choice:

        # -------------------- CHỨC NĂNG 1 --------------------
        case "1":
            if len(product_list) == 0:
                print("Danh sách sản phẩm hiện đang trống.")
            else:
                print("Danh sách sản phẩm hiện tại:")
                order = 1
                for product in product_list:

                    if product["quantity"] == 0:
                        status = "Hết hàng"
                    elif product["quantity"] <= 5:
                        status = "Sắp hết hàng"
                    else:
                        status = "Còn hàng"

                    print(
                        f"  {order}. Mã SP: {product['product_id']} | "
                        f"Tên: {product['product_name']} | "
                        f"Giá: {product['price']} | "
                        f"Tồn kho: {product['quantity']} | "
                        f"Đã bán: {product['sold']} | "
                        f"Trạng thái: {status}"
                    )
                    order = order + 1

        # -------------------- CHỨC NĂNG 2 --------------------
        case "2":
            sell_id = input("Nhập mã sản phẩm khách muốn mua: ").strip().upper()
            found_index = -1
            for i in range(len(product_list)):
                if product_list[i]["product_id"] == sell_id:
                    found_index = i
                    break

            if found_index == -1:
                print("Không tìm thấy sản phẩm cần bán!")
            else:
                # Khai báo rõ kiểu int để tránh str | int
                sell_qty: int = 0
                while sell_qty <= 0:
                    try:
                        raw_input = input("Nhập số lượng khách mua: ")
                        sell_qty = int(raw_input)
                        if sell_qty <= 0:
                            print("Số lượng mua không hợp lệ!")
                    except ValueError:
                        print("Số lượng mua không hợp lệ!")

                if sell_qty > product_list[found_index]["quantity"]:
                    print("Số lượng trong kho không đủ để bán!")
                else:
                    product_list[found_index]["quantity"] = product_list[found_index]["quantity"] - sell_qty
                    product_list[found_index]["sold"] = product_list[found_index]["sold"] + sell_qty

                    total_payment = product_list[found_index]["price"] * sell_qty
                    print(f"Bán hàng thành công! Khách cần thanh toán: {total_payment} VNĐ")

        # -------------------- CHỨC NĂNG 3 --------------------
        case "3":
            import_id = input("Nhập mã sản phẩm cần nhập thêm: ").strip().upper()

            found_index = -1
            for i in range(len(product_list)):
                if product_list[i]["product_id"] == import_id:
                    found_index = i
                    break

            if found_index == -1:
                print("Không tìm thấy sản phẩm cần nhập kho!")
            else:
                # Khai báo rõ kiểu int để tránh str | int
                add_qty: int = 0
                while add_qty <= 0:
                    try:
                        raw_input = input("Nhập số lượng nhập thêm: ")
                        add_qty = int(raw_input)
                        if add_qty <= 0:
                            print("Số lượng nhập kho không hợp lệ!")
                    except ValueError:
                        print("Số lượng nhập kho không hợp lệ!")

                product_list[found_index]["quantity"] = product_list[found_index]["quantity"] + add_qty
                print(f"Nhập kho thành công! Tồn kho hiện tại: {product_list[found_index]['quantity']}")

        # -------------------- CHỨC NĂNG 4 --------------------
        case "4":
            total_revenue = 0
            best_sold = -1
            best_name = ""
            order = 1

            print("=" * 47)
            print("   BÁO CÁO DOANH THU CỬA HÀNG YODY")
            print("=" * 47)

            for product in product_list:
                revenue = product["price"] * product["sold"]
                total_revenue = total_revenue + revenue

                if product["sold"] > best_sold:
                    best_sold = product["sold"]
                    best_name = product["product_name"]

                print(
                    f"  {order}. {product['product_name']} | "
                    f"Đã bán: {product['sold']} | "
                    f"Doanh thu: {revenue}"
                )
                order = order + 1

            print()
            if total_revenue == 0:
                print("Chưa có doanh thu phát sinh.")
            else:
                print(f"Tổng doanh thu: {total_revenue}")
                print(f"Sản phẩm bán chạy nhất: {best_name}")

        # -------------------- CHỨC NĂNG 5 --------------------
        case "5":
            print("Thoát chương trình.")
            break

        # -------------------- LỰA CHỌN KHÔNG HỢP LỆ --------------------
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập lại!")