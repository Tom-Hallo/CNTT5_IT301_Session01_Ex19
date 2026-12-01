"""Công cụ tra cứu bằng dòng lệnh cho bộ phận chăm sóc khách hàng của Shopee."""


def find_order(orders, code):
    """Trả về (vị trí tính từ 1 của đơn có mã code, số đơn đã xét); không có thì (None, số đơn đã xét) (xem đề, mục 2.1)."""
    target_code = code.strip().upper()
    checked = 0

    for idx, order in enumerate(orders, start=1):
        checked += 1
        if order["code"].strip().upper() == target_code:
            return idx, checked

    return None, checked


def count_status(orders, status):
    """Trả về số đơn có trạng thái status, không phân biệt hoa thường (xem đề, mục 2.1)."""
    target_status = " ".join(status.strip().lower().split())
    total = 0

    for order in orders:
        current_status = " ".join(order["status"].strip().lower().split())
        if current_status == target_status:
            total += 1

    return total


def orders_of(orders, buyer):
    """Trả về list mã đơn của khách buyer, theo thứ tự trong orders (xem đề, mục 2.1)."""
    target_buyer = buyer.strip().lower()
    result = []

    for order in orders:
        if order["buyer"].strip().lower() == target_buyer:
            result.append(order["code"])

    return result


def duplicate_codes(orders):
    """Trả về list các mã đơn xuất hiện từ hai lần trở lên, xếp tăng dần, mỗi mã một lần (xem đề, mục 2.1)."""
    if len(orders) < 2:
        return []

    sorted_codes = sorted(order["code"].strip().upper() for order in orders)
    duplicates = []

    for i in range(1, len(sorted_codes)):
        if sorted_codes[i] == sorted_codes[i - 1]:
            if not duplicates or duplicates[-1] != sorted_codes[i]:
                duplicates.append(sorted_codes[i])

    return duplicates


def handle(orders, line):
    """Xử lý một dòng lệnh, trả về thông báo (xem đề, mục 2.2 và 3)."""
    parts = line.strip().split()
    if not parts:
        return "Chưa nhập lệnh."

    command = parts[0].upper()

    if command == "TIM":
        if len(parts) < 2:
            return "Thiếu thông tin. Cú pháp: TIM <mã đơn>"
        code = parts[1].upper()
        pos, checked = find_order(orders, code)
        if pos is None:
            return f"Không tìm thấy {code} (đã xét {checked} đơn)."
        status_text = orders[pos - 1]["status"]
        return f"Đơn {code}: {status_text} (vị trí {pos}, đã xét {checked} đơn)."

    if command == "DEM":
        if len(parts) < 2:
            return "Thiếu thông tin. Cú pháp: DEM <trạng thái>"
        status_query = " ".join(parts[1:]).lower()
        count = count_status(orders, status_query)
        return f'Có {count} đơn "{status_query}".'

    if command == "KHACH":
        if len(parts) < 2:
            return "Thiếu thông tin. Cú pháp: KHACH <mã khách>"
        buyer = parts[1].lower()
        codes = orders_of(orders, buyer)
        if not codes:
            return f"Khách {buyer} chưa có đơn."
        joined_codes = ", ".join(codes)
        return f"Khách {buyer} có {len(codes)} đơn: {joined_codes}."

    if command == "TRUNG":
        dups = duplicate_codes(orders)
        if not dups:
            return "Không có mã đơn trùng."
        joined_dups = ", ".join(dups)
        return f"Có {len(dups)} mã đơn trùng: {joined_dups}."

    return f"Lệnh không hợp lệ: {command}"


if __name__ == "__main__":
    orders = [
        {"code": "DH1001", "buyer": "an.nguyen", "status": "Đang giao"},
        {"code": "DH1002", "buyer": "binh.tran", "status": "Đã giao"},
        {"code": "DH1003", "buyer": "an.nguyen", "status": "Chờ lấy hàng"},
        {"code": "DH1004", "buyer": "chi.le", "status": "Đang giao"},
        {"code": "DH1002", "buyer": "binh.tran", "status": "Đã giao"},
        {"code": "DH1005", "buyer": "an.nguyen", "status": "Đã hủy"},
    ]
    for line in ["TIM dh1004", "TIM DH9999", "  dem   đang giao ", "KHACH An.Nguyen", "KHACH dung.pham",
                 "TRUNG", "TIM", "XOA DH1001", ""]:
        print(">", line)
        print(handle(orders, line))
