def display_orders(orders):
    if not orders:
        print("Danh sách đơn hàng trống!")
        return

    print(f"{'Mã HD':<10}{'Tên đại lý':<25}{'Giá trị':>15}{'Trạng thái':>15}")
    print("-" * 65)

    for order in orders:
        print(f"{order['id']:<10}{order['name']:<25}{order['price']:>15,}{order['status']:>15}")

def input_non_empty(message):
    while True:
        value = input(message).strip()
        if value:
            return value
        print("Không được để trống!")
def input_price():
    while True:
        try:
            price = int(input("Nhập giá trị đơn hàng: "))
            if price > 0:
                return price
            else:
                print("Giá phải > 0!")
        except:
            print("Phải nhập số hợp lệ!")

def add_order(orders):
    order_id = input_non_empty("Nhập mã đơn hàng: ")

    # check trùng mã
    for o in orders:
        if o['id'] == order_id:
            print("ERR-01: Mã đơn hàng đã tồn tại!")
            return

    name = input_non_empty("Nhập tên đại lý: ")
    price = input_price()

    new_order = {
        'id': order_id,
        'name': name,
        'price': price,
        'status': 'Unpaid'
    }

    orders.append(new_order)
    print("Thêm đơn hàng thành công!")

def update_order_status(orders):
    order_id = input("Nhập mã đơn cần cập nhật: ").strip()

    for o in orders:
        if o['id'] == order_id:
            if o['status'] == 'Paid':
                print("ERR-04: Đơn hàng đã thanh toán trước đó!")
                return
            else:
                o['status'] = 'Paid'
                print("Cập nhật thành công!")
                return

    print("ERR-03: Không tìm thấy đơn hàng!")

def calculate_revenue(orders):
    total = 0

    for o in orders:
        if o['status'] == 'Paid':
            total += o['price']

    discount_percent = 0
    discount_amount = 0

    if total >= 100_000_000:
        discount_percent = 5
        discount_amount = total * 0.05

    return (total, discount_percent, discount_amount)

def main():
    orders = [
        {'id': 'HD01', 'name': 'Dai ly Hoang Long', 'price': 45000000, 'status': 'Paid'},
        {'id': 'HD02', 'name': 'Tap hoa Minh Thu', 'price': 15000000, 'status': 'Unpaid'}
    ]

    while True:
        print("\n===== MENU =====")
        print("1. Xem danh sách đơn hàng")
        print("2. Thêm đơn hàng")
        print("3. Cập nhật trạng thái")
        print("4. Tính doanh thu")
        print("5. Thoát")

        try:
            choice = int(input("Chọn chức năng: "))
        except:
            print("Vui lòng nhập số hợp lệ!")
            continue

        if choice == 1:
            display_orders(orders)

        elif choice == 2:
            add_order(orders)

        elif choice == 3:
            update_order_status(orders)

        elif choice == 4:
            total, percent, discount = calculate_revenue(orders)

            print(f"Tổng doanh thu: {total:,} VND")
            print(f"Chiết khấu: {percent}%")
            print(f"Số tiền chiết khấu: {discount:,} VND")

        elif choice == 5:
            print("Thoát chương trình. Tạm biệt!")
            break

        else:
            print("Lựa chọn không hợp lệ!")
main()