"""Đối soát danh sách đơn giữa hệ thống Shopee và đơn vị vận chuyển."""


def normalize_code(code):
    """Có sẵn: chuẩn hóa mã đơn (bỏ khoảng trắng hai đầu, chữ hoa)."""
    return code.strip().upper()


def same_orders_v1(ours, carrier):
    """Giải pháp thứ nhất của bạn. Trả về True nếu hai list có cùng các mã đơn, mỗi mã cùng số lần, không kể thứ tự (xem đề, mục 2.1)."""

    # Khác số đơn, bẫy 3
    if len(ours) != len(carrier):

        return False

    # Cùng bằng 0 đơn, bẫy 4

    if len(ours) == 0:
        return True

    # chuẩn hóa 2 list
    normalize_ours = [normalize_code(order) for order in ours]
    normalize_carrier = [normalize_code(order) for order in carrier]

    # Biến cờ
    used = [False] * len(normalize_carrier)

    for code_ours in normalize_ours:
        found = False
        for j in range(len(normalize_carrier)):

            if not used[j] and normalize_carrier[j] == code_ours:
                used[j] = True
                found = True
                break
        if not found:
            return False

    return True
    # kiểm tra mã đơn
    raise NotImplementedError


def same_orders_v2(ours, carrier):
    """Giải pháp thứ hai của bạn, khác cách làm với giải pháp thứ nhất. Trả về như mục 2.1."""
    # Khác số đơn, bẫy 3
    if len(ours) != len(carrier):

        return False

    # Cùng bằng 0 đơn, bẫy 4

    if len(ours) == 0:
        return True

    # chuẩn hóa 2 list
    normalize_ours = [normalize_code(order) for order in ours]
    normalize_carrier = [normalize_code(order) for order in carrier]

    # sắp xếp lại 2 mảng
    sorted_ours = sorted(normalize_ours)
    sorted_carrier = sorted(normalize_carrier)

    return sorted_ours == sorted_carrier

    # raise NotImplementedError


def reconcile_message(ours, carrier):
    """Trả về thông báo đối soát, dùng giải pháp bạn chọn (xem đề, mục 2.2)."""
    # khớp
    # Bẫy 3: Khác số lượng đơn -> báo lệch ngay
    if len(ours) != len(carrier):
        return f"Lệch: số đơn khác nhau ({len(ours)} và {len(carrier)})."

    # Bẫy 4: Cả hai bên đều chưa có đơn
    if len(ours) == 0:
        return "Chưa có đơn để đối soát."

    # Đối chiếu chi tiết từng mã đơn bằng giải pháp tối ưu O(n log n)
    if same_orders_v2(ours, carrier):
        return f"Khớp {len(ours)} đơn."

    return "Lệch: có mã đơn không khớp."
    # raise NotImplementedError


if __name__ == "__main__":
    # ours = ["DH9001", "DH9002", "DH9002"]
    # carrier = ["DH9001", "DH9001", "DH9002"]
    ours = ["DH9001", "DH9002", "DH9003", "DH9004", "DH9005"]
    carrier = ["DH9003", " dh9001", "DH9005", "DH9002", "DH9004 "]
    # print("Ngày 11/11:", same_orders_v1(ours, carrier),
    #       same_orders_v2(ours, carrier), "|", reconcile_message(ours, carrier))
    # print("Thiếu một đơn:", reconcile_message(ours, carrier[:4]))
    # twice = ["DH9001", "DH9001", "DH9002"]
    # print("Trùng số lần khác nhau:", same_orders_v1(twice, [
    #       "DH9001", "DH9002", "DH9002"]), same_orders_v2(twice, ["DH9001", "DH9002", "DH9002"]))
    # print("Sai một mã:", reconcile_message(
    #     ours, ["DH9003", "DH9001", "DH9005", "DH9002", "DH9006"]))
    # print("Hai bên chưa có đơn:", reconcile_message([], []))
    # print("List của đơn vị vận chuyển giữ nguyên:", carrier)
    print(same_orders_v1(ours, carrier))
    print(same_orders_v2(ours, carrier))
