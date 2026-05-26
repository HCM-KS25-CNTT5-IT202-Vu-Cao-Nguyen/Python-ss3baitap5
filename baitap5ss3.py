# =========================================================
# PHÂN TÍCH HỆ THỐNG
# ---------------------------------------------------------
# - Hệ thống cần nhập thông tin cho nhiều nhân viên.
# - Dữ liệu phải được kiểm tra hợp lệ trước khi lưu.
# - Nếu nhập sai:
#     + Lương <= 0 -> bắt nhập lại
#     + KPI không nằm trong khoảng 1.0 -> 5.0 -> bắt nhập lại
#     + Số năm kinh nghiệm < 0 -> bắt nhập lại
# - Sau khi nhập thành công:
#     + In Hồ sơ Điện tử
#     + In Log hệ thống bằng type()
# - Có vòng lặp ngoài để tiếp tục nhập nhân viên khác.
# =========================================================

print("==============================================")
print("     KIOSK HR: CẬP NHẬT HỒ SƠ & ĐÁNH GIÁ KPI")
print("==============================================")

# Vòng lặp tổng của chương trình
while True:

    print("\n[Nhập thông tin nhân viên]")

    # =========================
    # Nhập dữ liệu chuỗi
    # =========================
    employee_id = input("1. Enter Employee ID: ")
    employee_name = input("2. Enter Full Name: ")

    # =========================
    # Validation lương
    # =========================
    while True:
        current_salary = float(
            input("3. Enter current Salary in VND (Number > 0): ")
        )

        if current_salary <= 0:
            print("[!] Lỗi: Lương không thể là số âm hoặc bằng 0. Vui lòng nhập lại!")
        else:
            break

    # =========================
    # Validation KPI
    # =========================
    while True:
        performance_score = float(
            input("4. Enter Performance Score (1.0 to 5.0): ")
        )

        if performance_score < 1.0 or performance_score > 5.0:
            print("[!] Lỗi: Điểm KPI phải nằm trong khoảng từ 1.0 đến 5.0!")
        else:
            break

    # =========================
    # Validation kinh nghiệm
    # =========================
    while True:
        experience_years = int(
            input("5. Enter Year of Experience (Integer >= 0): ")
        )

        if experience_years < 0:
            print("[!] Lỗi: Số năm kinh nghiệm không hợp lệ!")
        else:
            break

    # =========================
    # In hồ sơ điện tử
    # =========================
    print("\n==============================================")
    print("              E-PROFILE CẬP NHẬT")
    print("==============================================")

    print(f"- ID: {employee_id}")
    print(f"- Name: {employee_name}")
    print(f"- Salary: {current_salary} VND")
    print(f"- KPI Score: {performance_score} / 5.0")
    print(f"- Experience: {experience_years} years")

    # =========================
    # In log hệ thống
    # =========================
    print("==============================================")
    print("                 IT SYSTEM LOG")
    print("==============================================")

    print("employee_id        |", type(employee_id))
    print("employee_name      |", type(employee_name))
    print("current_salary     |", type(current_salary))
    print("performance_score  |", type(performance_score))
    print("experience_years   |", type(experience_years))

    print("______________________________________________")

    # =========================
    # Hỏi tiếp tục
    # =========================
    continue_program = input(
        "\nDo you want to enter another employee? (y/n): "
    )

    if continue_program.lower() == "n":
        print("\nĐang tắt Kiosk... Tạm biệt!")
        break