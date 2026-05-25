print("--Phân Loại Ưu Tiên Bệnh Nhân Theo Tuổi--")

full_name = input("Nhập Họ và tên: ")
birthday = int(input("Nhập tuổi: "))



if full_name.strip() == "":
    print("LỖI: Không được bỏ trống họ tên!")

elif birthday < 0 or birthday > 150:
    print("LỖI: Tuổi nằm ngoài phạm vi con người (0-150)!")



else:

    if birthday < 6:
        result = "ƯU TIÊN: Bệnh nhi - Chuyển thẳng phòng khám Nhi."

    elif birthday >= 80:
        result = "ƯU TIÊN: Người cao tuổi - Hỗ trợ xe lăn, chuyển phòng khám Lão khoa."

    else:
        result = "KHÁM THƯỜNG: Vui lòng lấy số thứ tự và chờ tới lượt tại sảnh."


    print("\n===== PHIẾU KHÁM BỆNH ĐIỆN TỬ =====")
    print(f"Họ tên: {full_name}")
    print(f"Tuổi: {birthday}")
    print(f"Phân luồng: {result}")