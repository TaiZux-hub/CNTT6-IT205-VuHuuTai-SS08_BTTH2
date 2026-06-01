coupon_list = []
description = ""

while True:
    print("\n===== HỆ THỐNG KIỂM DUYỆT SẢN PHẨM SHOPEE =====")
    print("1. Nhập dữ liệu sản phẩm")
    print("2. Chuẩn hóa tên shop")
    print("3. Kiểm tra mã giảm giá")
    print("4. Tìm kiếm và thay thế từ khóa")
    print("5. Thoát")

    choice = input("Nhập lựa chọn: ")

    if not choice.isdigit():
        print("Lựa chọn không hợp lệ!")
        continue

    match choice:
        case "1":
            shop_name = input("Tên shop: ")
            product_name = input("Tên sản phẩm: ")
            description = input("Mô tả sản phẩm: ")
            category = input("Danh mục sản phẩm: ")
            keywords = input("Danh sách từ khóa: ")

            if shop_name.strip() == "":
                print("Tên shop không được bỏ trống")
                continue

            if description.strip() == "":
                print("Mô tả sản phẩm không được rỗng")
                continue

            shop_name = shop_name.strip()
            product_name = product_name.strip().title()
            description = description.strip()
            category = category.strip().lower()

            keyword_list = keywords.split(",")

            for i in range(len(keyword_list)):
                keyword_list[i] = keyword_list[i].strip()

            print("\n===== BÁO CÁO =====")
            print("Tên shop:", shop_name)
            print("Tên sản phẩm:", product_name)
            print("Mô tả:", description)
            print("Độ dài mô tả:", len(description))
            print("Danh mục:", category)
            print("Danh sách từ khóa:", keyword_list)
            print("Số lượng từ khóa:", len(keyword_list))
            print("Mô tả chữ thường:", description.lower())
            print("Mô tả chữ hoa:", description.upper())

        case "2":
            shop_name = input("Nhập tên shop: ")

            if shop_name.strip() == "":
                print("Tên shop không được bỏ trống")
            else:
                print("Tên shop ban đầu:", shop_name)

                shop_name = shop_name.strip().lower()
                shop_name = shop_name.replace(" ", "-")

                if not shop_name.startswith("shop-"):
                    shop_name = "shop-" + shop_name

                print("Tên shop sau chuẩn hóa:", shop_name)

        case "3":
            coupon = input("Nhập mã giảm giá: ")

            if coupon == "":
                print("Mã giảm giá không được rỗng")

            elif " " in coupon:
                print("Mã giảm giá không được chứa khoảng trắng")

            elif len(coupon) < 6 or len(coupon) > 12:
                print("Mã giảm giá phải từ 6 đến 12 ký tự")

            elif not coupon.isupper():
                print("Mã giảm giá phải viết hoa toàn bộ")

            elif not coupon.isalnum():
                print("Mã giảm giá chỉ được chứa chữ cái và số")

            elif not coupon.startswith("SALE"):
                print("Mã giảm giá phải bắt đầu bằng SALE")

            else:
                print("Mã giảm giá hợp lệ")

                coupon_list.append(coupon)

                print("Danh sách mã giảm giá:")
                print(coupon_list)

        case "4":
            if description.strip() == "":
                print("Chưa có mô tả sản phẩm")
                continue

            old_keyword = input("Nhập từ khóa cần tìm: ")
            new_keyword = input("Nhập từ khóa thay thế: ")

            count_keyword = description.count(old_keyword)

            if count_keyword > 0:
                description = description.replace(
                    old_keyword,
                    new_keyword
                )

                print("Số lần xuất hiện:", count_keyword)
                print("Mô tả sau khi thay thế:")
                print(description)

            else:
                print("Không tìm thấy từ khóa")

        case "5":
            print("Thoát chương trình")
            break

        case _:
            print("Lựa chọn không hợp lệ!")