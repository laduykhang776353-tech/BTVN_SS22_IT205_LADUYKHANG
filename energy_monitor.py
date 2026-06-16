
"""
Energy Monitoring System.
"""

import logging


def show_devices(devices):
    """
    Display all devices in table format.
    """
    if not devices:
        print("Hệ thống hiện không có thiết bị nào.")
        return

    print("\n--- DANH SÁCH THIẾT BỊ ---")
    print(
        f"{'ID':<8}"
        f"{'LOCATION':<25}"
        f"{'OLD':<10}"
        f"{'NEW':<10}"
        f"{'STATUS':<12}"
    )

    print("-" * 65)

    for device in devices:
        print(
            f"{device['id']:<8}"
            f"{device['location']:<25}"
            f"{device['old_index']:<10}"
            f"{device['new_index']:<10}"
            f"{device['status']:<12}"
        )


def find_device(devices, device_id):
    """
    Find device by ID.
    """
    for device in devices:
        if device["id"].upper() == device_id.upper():
            return device

    return None


def get_valid_index(message):
    """
    Input non-negative index.
    """
    while True:
        try:
            value = int(input(message))

            if value < 0:
                print(
                    "ERR-E03: Chỉ số phải >= 0."
                )
                continue

            return value

        except ValueError:
            print(
                "Vui lòng nhập số hợp lệ."
            )


def update_indices(devices):
    """
    Update device indices.
    """
    device_id = input(
        "Nhập mã thiết bị: "
    ).strip()

    device = find_device(
        devices,
        device_id
    )

    if not device:
        print(
            "ERR-E01: Không tìm thấy "
            "thiết bị."
        )
        return

    old_index = get_valid_index(
        "Nhập chỉ số cũ: "
    )

    while True:
        new_index = get_valid_index(
            "Nhập chỉ số mới: "
        )

        if new_index < old_index:
            print(
                "ERR-E02: Chỉ số mới "
                "không được nhỏ hơn "
                "chỉ số cũ."
            )
            continue

        break

    device["old_index"] = old_index
    device["new_index"] = new_index

    logging.info(
        "Updated indices for %s",
        device_id
    )

    print(
        "Cập nhật chỉ số thành công."
    )


def activate_overload(devices):
    """
    Activate overload warning.
    """
    device_id = input(
        "Nhập mã thiết bị: "
    ).strip()

    device = find_device(
        devices,
        device_id
    )

    if not device:
        print(
            "ERR-E01: Không tìm thấy "
            "thiết bị."
        )
        return

    if device["status"] == "Overload":
        print(
            "ERR-E04: Thiết bị đã "
            "ở trạng thái Overload."
        )
        return

    consumption = (
        device["new_index"]
        - device["old_index"]
    )

    if consumption > 5000:
        device["status"] = "Overload"

        logging.warning(
            "Device %s overloaded. "
            "Consumption: %s kWh",
            device_id,
            consumption
        )

        print(
            "Kích hoạt cảnh báo "
            "quá tải thành công."
        )
    else:
        print(
            "Thiết bị chưa vượt "
            "ngưỡng cảnh báo."
        )


def calculate_energy_financials(
    devices
):
    """
    Calculate energy statistics.

    Returns:
        tuple:
        (
            total_consumption,
            discount_percent,
            final_cost
        )
    """
    total_consumption = 0

    for device in devices:
        total_consumption += (
            device["new_index"]
            - device["old_index"]
        )

    total_cost = (
        total_consumption * 3000
    )

    discount_percent = 0

    if total_consumption >= 50000:
        discount_percent = 3

    final_cost = (
        total_cost
        * (100 - discount_percent)
        / 100
    )

    return (
        total_consumption,
        discount_percent,
        final_cost
    )


def display_financial_report(
    devices
):
    """
    Display financial report.
    """
    (
        total_consumption,
        discount_percent,
        final_cost
    ) = calculate_energy_financials(
        devices
    )

    print(
        "\n--- BÁO CÁO NĂNG LƯỢNG ---"
    )

    print(
        f"Tổng điện tiêu thụ: "
        f"{total_consumption:,} kWh"
    )

    print(
        f"Chiết khấu áp dụng: "
        f"{discount_percent}%"
    )

    print(
        f"Tổng chi phí: "
        f"{final_cost:,.0f} VND"
    )


def display_menu():
    """
    Display menu.
    """
    print(
        "\n===== ENERGY MONITOR ====="
    )
    print(
        "1. Xem danh sách thiết bị"
    )
    print(
        "2. Cập nhật chỉ số điện"
    )
    print(
        "3. Kích hoạt cảnh báo"
    )
    print(
        "4. Tính chi phí năng lượng"
    )
    print(
        "5. Thoát"
    )


def main():
    """
    Main controller.
    """
    logging.basicConfig(
        level=logging.INFO,
        format=(
            "%(asctime)s - "
            "%(levelname)s - "
            "%(message)s"
        )
    )

    devices = [
        {
            "id": "M01",
            "location":
            "Mechanical Shop A",
            "old_index": 1200,
            "new_index": 4500,
            "status": "Normal"
        },
        {
            "id": "M02",
            "location":
            "Assembly Line B",
            "old_index": 2300,
            "new_index": 8500,
            "status": "Overload"
        }
    ]

    while True:
        display_menu()

        try:
            choice = int(
                input(
                    "\nChọn chức năng: "
                )
            )

            if choice == 1:
                show_devices(devices)

            elif choice == 2:
                update_indices(
                    devices
                )

            elif choice == 3:
                activate_overload(
                    devices
                )

            elif choice == 4:
                display_financial_report(
                    devices
                )

            elif choice == 5:
                print(
                    "Tạm biệt!"
                )
                break

            else:
                print(
                    "Lựa chọn "
                    "không hợp lệ."
                )

        except ValueError:
            print(
                "Vui lòng nhập "
                "số từ 1-5."
            )


if __name__ == "__main__":
    main()

