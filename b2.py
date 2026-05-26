voucher_data = []
description_text = ""

while True:
    print("""
HỆ THỐNG QUẢN LÝ SẢN PHẨM TIKTOK SHOP        
 1. Nhập thông tin sản phẩm và xem thống kê          
 2. Chuẩn hóa tên cửa hàng                           
 3. Kiểm tra voucher hợp lệ                          
 4. Tìm kiếm & thay thế nội dung mô tả               
 5. Thoát                                            
""")

    choice = input("Nhập lựa chọn của bạn (1-5): ")

    if choice.isdigit() == False:
        print("Lựa chọn không hợp lệ")
        continue

    choice = int(choice)

    match choice:

        case 1:

            store_name = input("Nhập tên cửa hàng: ")
            item_name = input("Nhập tên sản phẩm: ")
            description_text = input("Nhập mô tả sản phẩm: ")
            category = input("Nhập danh mục: ")
            search_keywords = input("Nhập keyword, cách nhau bằng dấu phẩy: ")

            if store_name.strip() == "":
                print("Tên cửa hàng không được để trống")
                continue

            if description_text.strip() == "":
                print("Mô tả sản phẩm không được để trống")
                continue

            store_name = store_name.strip()

            item_name = item_name.strip().title()

            description_text = description_text.strip()

            total_character = len(description_text)

            category = category.strip().lower()

            keyword_list = search_keywords.split(",")

            clean_keywords = []

            for keyword in keyword_list:
                clean_keywords.append(keyword.strip())

            total_keyword = len(clean_keywords)

            print("\n===== THỐNG KÊ SẢN PHẨM =====")

            print(f"Tên cửa hàng: {store_name}")

            print(f"Tên sản phẩm: {item_name}")

            print(f"Mô tả sản phẩm: {description_text}")

            print(f"Số ký tự mô tả: {total_character}")

            print(f"Danh mục: {category}")

            print(f"Từ khóa tìm kiếm: {clean_keywords}")

            print(f"Số lượng keyword: {total_keyword}")

            print(f"Mô tả chữ thường: {description_text.lower()}")

            print(f"Mô tả chữ hoa: {description_text.upper()}")

        case 2:

            store_name = input("Nhập tên cửa hàng cần chuẩn hóa: ")

            if store_name.strip() == "":
                print("Tên cửa hàng không hợp lệ")
                continue

            original_name = store_name

            store_name = store_name.strip().lower()

            store_name = "_".join(store_name.split())

            if store_name.startswith("store_") == False:
                store_name = "store_" + store_name

            print(f"Tên cũ: {original_name}")

            print(f"Tên sau chuẩn hóa: {store_name}")

        case 3:

            voucher_code = input("Nhập mã voucher: ")

            if voucher_code.strip() == "":
                print("Voucher không được để trống")

            elif " " in voucher_code:
                print("Voucher không được chứa khoảng trắng")

            elif len(voucher_code) < 5 or len(voucher_code) > 10:
                print("Voucher phải từ 5 -> 10 ký tự")

            elif voucher_code.isupper() == False:
                print("Voucher phải viết in hoa")

            elif voucher_code.isalnum() == False:
                print("Voucher chỉ được chứa chữ và số")

            elif voucher_code.startswith("DISCOUNT") == False:
                print("Voucher phải bắt đầu bằng DISCOUNT")

            else:
                print("Voucher hợp lệ")

                voucher_data.append(voucher_code)

                print("Danh sách voucher hiện tại:")

                print(voucher_data)

        case 4:

            if description_text.strip() == "":
                print("Chưa có dữ liệu mô tả sản phẩm")
                continue

            old_word = input("Nhập từ khóa cần tìm: ")

            new_word = input("Nhập từ khóa thay thế: ")

            if old_word in description_text:

                total_found = description_text.count(old_word)

                updated_description = description_text.replace(old_word, new_word)

                print(f"Từ khóa xuất hiện {total_found} lần")

                print("Mô tả sau khi cập nhật:")

                print(updated_description)

            else:
                print("Không tìm thấy từ khóa cần thay thế")

        case 5:

            print("Đã thoát hệ thống")

            break

        case _:

            print("Vui lòng chọn đúng chức năng từ 1 đến 5")