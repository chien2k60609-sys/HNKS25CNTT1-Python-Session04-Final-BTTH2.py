import functools

product_list = [
    "P01-Tai Nghe Bluetooth-550000-4.5",
    "P02-Chuột Không Dây-250000-4.8",
    "P03-Bàn Phím Cơ-850000-4.5"
]

def display_labels():
    print("--- DANH SÁCH TEM NHÃN ---")
    template = "Mã: {code:<10} | Tên: {name:<20} | Giá: {price} VND | Rating: {rating}*"
    for product in product_list:
        try:
            data = product.split("-")
            code = data[0]
            name = data[1]
            price = int(data[2])
            rating = data[3]
            info = {
                "code": code,
                "name": name,
                "price": f"{price:,}",
                "rating": rating
            }
            print(template.format_map(info))
        except IndexError:
            code = product.split("-")[0]
            print(f"Bỏ qua sản phẩm {code} do sai cấu trúc dữ liệu")
        except ValueError:
            code = product.split("-")[0]
            print(f"Bỏ qua sản phẩm {code} do dữ liệu không hợp lệ")

def product_key(product):
    try:
        data = product.split("-")
        rating = float(data[3])
        if not data[2].isdigit():
            return (999999, 999999)
        price = int(data[2])
        return (-rating, price)
    except:
        return (999999, 999999)

def sort_products():
    print("--- SẮP XẾP SẢN PHẨM ---")
    product_list.sort(key=product_key)
    print("Đã sắp xếp thành công! Cập nhật danh sách:")
    for i in range(len(product_list)):
        print(f"{i+1}. {product_list[i]}")

def calculate_total_value():
    print("--- TỔNG GIÁ TRỊ KHO ---")
    prices = []
    for product in product_list:
        try:
            data = product.split("-")
            if data[2].isdigit():
                prices.append(int(data[2]))
        except IndexError:
            continue
    total = functools.reduce(lambda a, b: a + b, prices, 0)
    print(f"Tổng giá trị các mặt hàng hiện tại là: {total:,} VND.")

while True:
    print("""
============= E-COMMERCE ANALYTICS =============
1. Hiển thị tem nhãn sản phẩm
2. Sắp xếp sản phẩm thông minh
3. Tính tổng giá trị kho hàng
4. Đóng hệ thống
================================================
""")
    choice = int(input("Chọn chức năng (1-4): "))
    match choice:
        case 1:
            display_labels()
        case 2:
            sort_products()
        case 3:
            calculate_total_value()
        case 4:
            print("Đóng hệ thống thành công!")
            break
        case _:
            print("Lựa chọn không hợp lệ, vui lòng nhập số từ 1-4!")