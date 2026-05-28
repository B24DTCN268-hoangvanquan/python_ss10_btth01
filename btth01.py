cart_items = [
    ["P001", "Dien thoai iPhone 15", 1, 25000000],
    ["P002", "Op lung Silicon", 2, 150000]
]
while True:

    print("""
================================================
        SHOPEE CART MANAGEMENT SYSTEM
================================================

[1] Xem chi tiết giỏ hàng & Tính tổng tiền
[2] Thêm sản phẩm mới / Cộng dồn số lượng
[3] Cập nhật số lượng của một sản phẩm
[4] Xóa sản phẩm khỏi giỏ hàng
[5] Thoát chương trình
""")

    choice = int(input("Mời bạn chọn chức năng (1-5): ").strip())

    if choice == 1:
        print("\n—— CHI TIẾT GIỎ HÀNG ——")
        print("STT | Mã SP | Tên Sản Phẩm | SL | Đơn Giá | Thành Tiền")

        total_quantity = 0
        total_price = 0

        for i in range(len(cart_items)):

            product_id = cart_items[i][0]
            product_name = cart_items[i][1]
            quantity = cart_items[i][2]
            price = cart_items[i][3]
            subtotal = quantity * price
            total_quantity += quantity
            total_price += subtotal

            print(f"{i+1} | {product_id} | {product_name} | {quantity} | {price:,}đ | {subtotal:,}đ")

        print("\n=> Tổng số lượng sản phẩm trong giỏ:", total_quantity)
        print(f"=> TỔNG TIỀN THANH TOÁN: {total_price:,}đ\n")

    elif choice == 2:

        product_id = input("Nhập mã sản phẩm: ").strip().upper()
        product_name = input("Nhập tên sản phẩm: ").strip()
        quantity = input("Nhập số lượng: ").strip()
        price = input("Nhập đơn giá: ").strip()

        if not quantity.isdigit() or not price.isdigit():
            print("\n[Lỗi] Số lượng và đơn giá phải là số!\n")
            continue

        quantity = int(quantity)
        price = int(price)

        if quantity <= 0 or price < 0:
            print("\n[Lỗi] Số lượng hoặc đơn giá không hợp lệ!\n")
            continue

        for item in cart_items:
            if item[0] == product_id:
                item[2] += quantity
                print("\nĐã cộng dồn số lượng sản phẩm!\n")
                break
        else:

            cart_items.append([
                product_id,
                product_name,
                quantity,
                price
            ])

            print("\nĐã thêm sản phẩm mới!\n")

    elif choice == 3:
        product_id = input("Nhập mã sản phẩm cần cập nhật: ").strip().upper()
        new_quantity = input("Nhập số lượng mới: ").strip()
        if not new_quantity.isdigit():
            print("\n[Lỗi] Số lượng phải là số!\n")
            continue
        new_quantity = int(new_quantity)
        if new_quantity <= 0:
            print("\n[Lỗi] Số lượng phải lớn hơn 0!\n")
            continue
        for item in cart_items:
            if item[0] == product_id:
                item[2] = new_quantity
                print("\nCập nhật số lượng thành công!\n")
                break
        else:
            print("\nMã sản phẩm không tồn tại trong giỏ hàng.\n")
    elif choice == 4:
        product_id = input("Nhập mã sản phẩm cần xóa: ").strip().upper()
        for item in cart_items:
            if item[0] == product_id:
                cart_items.remove(item)
                print("\nXóa sản phẩm thành công!\n")
                break

        else:
            print("\nMã sản phẩm không tồn tại trong giỏ hàng.\n")

    elif choice == 5:

        print("\nCảm ơn bạn đã sử dụng hệ thống!")

        break
    else:

        print("\n[Lỗi] Lựa chọn không hợp lệ!\n")