raw_logs = []
processed_logs = []


def clean_logs():
    """
    Nhập và làm sạch dữ liệu log.
    """
    global raw_logs

    print("\n--- NẠP DỮ LIỆU LOG ---")

    raw_text = input(
        "Nhập chuỗi log thô (cách nhau bởi dấu ;): "
    )

    table = str.maketrans("", "", "!@#$")

    clean_text = raw_text.translate(table)

    raw_logs = [
        log.strip()
        for log in clean_text.split(";")
        if log.strip()
    ]

    print(
        f"Đã làm sạch và lưu {len(raw_logs)} dòng log vào hệ thống."
    )


def filter_logs():
    """
    Lọc log ERROR và CRITICAL bằng List Comprehension.
    """
    global processed_logs

    if len(raw_logs) == 0:
        print(
            "Chưa có dữ liệu log, vui lòng thực hiện chức năng 1"
        )
        return

    processed_logs = [
        log
        for log in raw_logs
        if "error" in log.lower()
        or "critical" in log.lower()
    ]

    print("\n--- LỌC CẢNH BÁO ---")

    if len(processed_logs) == 0:
        print("Không tìm thấy cảnh báo nguy hiểm.")
        return

    print(
        f"Tìm thấy {len(processed_logs)} cảnh báo nguy hiểm:"
    )

    for log in processed_logs:
        print(f"- {log}")


def mask_ip():
    """
    Mã hóa địa chỉ IP trong log nguy hiểm.
    """
    if len(raw_logs) == 0:
        print(
            "Chưa có dữ liệu log, vui lòng thực hiện chức năng 1"
        )
        return

    if len(processed_logs) == 0:
        print("Chưa có log nguy hiểm để mã hóa.")
        return

    safe_logs = []

    for log in processed_logs:
        words = log.split()

        for i in range(len(words)):
            if "." in words[i]:
                parts = words[i].split(".")

                if len(parts) == 4:
                    words[i] = ".".join(
                        [parts[0], parts[1], "*", "*"]
                    )

        safe_logs.append(" ".join(words))

    print("\n--- MÃ HÓA IP ---")
    print("Báo cáo log an toàn:")

    for i in range(len(safe_logs)):
        print(f"{i + 1}. {safe_logs[i]}")

    return safe_logs





def main():
    """
    Hàm điều khiển chương trình.
    """
    while True:
        print("\n============= SECURITY LOG ANALYZER =============")
        print("1. Nhập và làm sạch dữ liệu Log thô")
        print("2. Lọc các Log cảnh báo mức độ cao (ERROR/CRITICAL)")
        print("3. Mã hóa địa chỉ IP (Masking)")
        print("4. Đóng hệ thống")
        print("=================================================")

        choice = input(
            "Chọn chức năng (1-4): "
        ).strip()

        if choice == "1":
            clean_logs()

        elif choice == "2":
            filter_logs()

        elif choice == "3":
            mask_ip()

        elif choice == "4":
            print("Đóng hệ thống thành công!")
            break

        else:
            print(
                "Lựa chọn không hợp lệ!"
            )


main()