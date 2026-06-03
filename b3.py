# (1) Phân tích và thiết kế giải pháp
# 1. Phân tích Input/Output
# Input
# Lựa chọn menu (int): từ 1 → 5.
# Mã sản phẩm (string).
# Tên sản phẩm (string).
# Giá sản phẩm (int).
# Số lượng sản phẩm (int).
# Output
# Danh sách sản phẩm hiện tại.
# Thông báo thêm, cập nhật, xóa thành công.
# Thông báo lỗi khi dữ liệu không hợp lệ.
# Thông báo thoát chương trình.
# 2. Đề xuất giải pháp
# Sử dụng list chứa các dictionary để lưu danh sách sản phẩm.
# Dùng vòng lặp while để hiển thị menu liên tục.
# Dùng strip() và upper() để chuẩn hóa mã sản phẩm.
# Dùng vòng lặp for để tìm kiếm sản phẩm theo mã.
# Dùng append() để thêm sản phẩm mới.
# Dùng remove() để xóa sản phẩm.
# Kiểm tra:
# Mã sản phẩm không trùng.
# Giá và số lượng > 0.
# Menu chỉ nhận từ 1 đến 5.
# 3. Thiết kế thuật toán
# Khởi tạo product_list

# Lặp vô hạn:
#     Hiển thị menu
#     Nhập lựa chọn

#     Nếu chọn 1:
#         Hiển thị danh sách sản phẩm

#     Nếu chọn 2:
#         Nhập thông tin sản phẩm
#         Chuẩn hóa mã sản phẩm
#         Kiểm tra mã trùng
#         Kiểm tra giá và số lượng
#         Thêm sản phẩm mới

#     Nếu chọn 3:
#         Nhập mã sản phẩm
#         Tìm sản phẩm
#         Nếu tìm thấy:
#             Cập nhật tên, giá, số lượng
#         Ngược lại:
#             Thông báo không tìm thấy

#     Nếu chọn 4:
#         Nhập mã sản phẩm
#         Tìm và xóa sản phẩm
#         Nếu không tìm thấy:
#             Thông báo lỗi

#     Nếu chọn 5:
#         Thoát chương trình
#         Kết thúc vòng lặp

# (2) Code Python hoàn chỉnh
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

    try:
        choice = int(input("Nhập lựa chọn: "))
    except ValueError:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")
        continue

    if choice == 1:
        if len(product_list) == 0:
            print("Danh sách sản phẩm hiện đang trống.")
        else:
            print("\nDanh sách sản phẩm hiện tại:\n")
            for i, product in enumerate(product_list, start=1):
                print(
                    f"{i}. Mã SP: {product['product_id']} | "
                    f"Tên: {product['product_name']} | "
                    f"Giá: {product['price']} | "
                    f"Số lượng: {product['quantity']}"
                )

    elif choice == 2:
        product_id = input("Nhập mã sản phẩm: ").strip().upper()

        duplicate = False
        for product in product_list:
            if product["product_id"] == product_id:
                duplicate = True
                break

        if duplicate:
            print("Mã sản phẩm bị trùng")
            continue

        product_name = input("Nhập tên sản phẩm: ")

        try:
            price = int(input("Nhập giá sản phẩm: "))
            quantity = int(input("Nhập số lượng sản phẩm: "))

            if price <= 0 or quantity <= 0:
                print("Giá/Số lượng không hợp lệ")
                continue

        except ValueError:
            print("Giá/Số lượng không hợp lệ")
            continue

        new_product = {
            "product_id": product_id,
            "product_name": product_name,
            "price": price,
            "quantity": quantity
        }

        product_list.append(new_product)
        print("Thêm sản phẩm thành công")

    elif choice == 3:
        product_id = input(
            "Nhập mã sản phẩm cần cập nhật: "
        ).strip().upper()

        found = False

        for product in product_list:
            if product["product_id"] == product_id:
                found = True

                product_name = input("Nhập tên mới: ")

                try:
                    price = int(input("Nhập giá mới: "))
                    quantity = int(input("Nhập số lượng mới: "))

                    if price <= 0 or quantity <= 0:
                        print("Giá/Số lượng không hợp lệ")
                        break

                except ValueError:
                    print("Giá/Số lượng không hợp lệ")
                    break

                product["product_name"] = product_name
                product["price"] = price
                product["quantity"] = quantity

                print("Cập nhật sản phẩm thành công")
                break

        if not found:
            print("Không tìm thấy mã sản phẩm cần cập nhật!")

    elif choice == 4:
        product_id = input(
            "Nhập mã sản phẩm cần xóa: "
        ).strip().upper()

        found = False

        for product in product_list:
            if product["product_id"] == product_id:
                product_list.remove(product)
                found = True
                print("Xóa sản phẩm thành công")
                break

        if not found:
            print("Không tìm thấy mã sản phẩm cần xoá!")

    elif choice == 5:
        print("Thoát chương trình.")
        break

    else:
        print("Lựa chọn không hợp lệ, vui lòng nhập lại!")