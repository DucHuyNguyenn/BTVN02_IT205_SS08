discount_codes = ""
shop_name = ""
product_name = ""
product_description = ""
category = ""
keywords = ""
while True:
    print("\n===== HỆ THỐNG KIỂM DUYỆT SẢN PHẨM =====")
    print("1. Nhập dữ liệu sản phẩm và xem báo cáo")
    print("2. Chuẩn hóa tên Shop")
    print("3. Kiểm tra mã giảm giá hợp lệ")
    print("4. Tìm kiếm và thay thế từ khóa")
    print("5. Thoát")
    choice = input("Nhập lựa chọn: ").strip()
    # Bẫy 4
    if not choice.isdigit():
        print("Lựa chọn không hợp lệ")
        continue
    choice = int(choice)
    # Bẫy 3
    if choice < 1 or choice > 5:
        print("Lựa chọn không hợp lệ")
        continue
    # ================= CHỨC NĂNG 1 =================
    if choice == 1:
        shop_name = input("Nhập tên shop: ")
        product_name = input("Nhập tên sản phẩm: ")
        product_description = input("Nhập mô tả sản phẩm: ")
        category = input("Nhập danh mục sản phẩm: ")
        keywords = input("Nhập danh sách từ khóa: ")
        # Bẫy 1
        if shop_name.strip() == "":
            print("Tên shop không được bỏ trống")
            continue
        # Bẫy 2
        if product_description.strip() == "":
            print("Mô tả sản phẩm không được rỗng")
            continue
        print("\n===== BÁO CÁO =====")
        print("Tên shop:", shop_name.strip())
        print("Tên sản phẩm:",product_name.strip().title())
        print("Mô tả sản phẩm:",product_description.strip())
        print("Độ dài mô tả:",len(product_description.strip()))
        new_category = category.strip().lower()
        while "  " in new_category:
            new_category = new_category.replace("  ", " ")
        print("Danh mục:", new_category)
        new_keywords = keywords.strip()
        while "  " in new_keywords:
            new_keywords = new_keywords.replace("  ", " ")
        print("Từ khóa:", new_keywords)
        keyword_count = len(new_keywords.replace(",", " ").split())
        print("Số lượng từ khóa:", keyword_count)
        print("Mô tả chữ thường:",product_description.lower())
        print("Mô tả chữ hoa:",product_description.upper())
    # ================= CHỨC NĂNG 2 =================
    elif choice == 2:
        shop = input("Nhập tên shop: ")
        if shop.strip() == "":
            print("Tên shop không được bỏ trống")
            continue
        print("Tên shop ban đầu:", shop)
        new_shop = shop.strip().lower()
        while "  " in new_shop:
            new_shop = new_shop.replace("  ", " ")
        new_shop = new_shop.replace(" ", "-")
        if not new_shop.startswith("shop-"):
            new_shop = "shop-" + new_shop
        print("Tên shop sau chuẩn hóa:", new_shop)
    # ================= CHỨC NĂNG 3 =================
    elif choice == 3:
        code = input("Nhập mã giảm giá: ").strip()
        if code == "":
            print("Mã giảm giá không được rỗng")
        elif " " in code:
            print("Mã giảm giá không được chứa khoảng trắng")
        elif len(code) < 6 or len(code) > 12:
            print("Mã giảm giá phải từ 6 đến 12 ký tự")
        elif code != code.upper():
            print("Mã giảm giá phải viết hoa toàn bộ")
        elif not code.startswith("SALE"):
            print("Mã giảm giá phải bắt đầu bằng SALE")
        else:
            valid = True
            for char in code:
                if not char.isalnum():
                    valid = False
                    break
            if valid:
                print("Mã giảm giá hợp lệ")
                if discount_codes == "":
                    discount_codes = code
                else:
                    discount_codes += ", " + code
                print("Danh sách mã giảm giá:",discount_codes)
            else:
                print("Mã giảm giá chỉ được chứa chữ cái và chữ số")
    # ================= CHỨC NĂNG 4 =================
    elif choice == 4:
        if product_description.strip() == "":
            print("Chưa có mô tả sản phẩm. Hãy nhập dữ liệu ở chức năng 1.")
            continue
        find_keyword = input("Nhập từ khóa cần tìm: ").strip()
        replace_keyword = input("Nhập từ khóa thay thế: ").strip()
        if find_keyword in product_description:
            count = product_description.count(find_keyword)
            new_description = (product_description.replace(find_keyword,replace_keyword))
            print("Số lần xuất hiện của từ khóa:",count)
            print("Mô tả sau khi thay thế:")
            print(new_description)
        else:
            print("Không tìm thấy từ khóa trong mô tả sản phẩm")
    # ================= CHỨC NĂNG 5 =================
    elif choice == 5:
        print("Thoát chương trình")
        break