import sys

bookings = [
    {
        "booking_id": "BK001",
        "room_name": "Phòng Thảo Luận A",
        "booked_by": "Phòng Marketing",
        "start_time": 9,
        "end_time": 12,
        "duration": 3,
        "category": "Tiêu chuẩn"
    }
]

def tracking_time_category(duration):
    if duration < 2:
        return "Ngắn"
    elif 2 <= duration < 4:
        return "Tiêu chuẩn"
    elif 4 <= duration < 6:
        return "Dài"
    else:
        return "Quá tải (Cần xem xét lại)"

def display_bookings():
    print(f"\n{'DANH SÁCH LỊCH ĐẶT PHÒNG HỌP':^80}")
    if not bookings:
        print("Hệ thống chưa có lịch đặt phòng nào.")
        return
        
    print(f"| {'Mã BK':<7} | {'Tên Phòng':<20} | {'Người Đặt':<15} | {'Bắt đầu':<7} | {'Kết thúc':<8} | {'Phân loại':<10} |")
    for bk in bookings:
        print(f"| {bk['booking_id']:<7} | {bk['room_name']:<20} | {bk['booked_by']:<15} | {bk['start_time']:^7} | {bk['end_time']:^8} | {bk['category']:<10} |")

def create_booking():
    print("\n--- ĐĂNG KÝ LỊCH ĐẶT PHÒNG MỚI ---")
    while True:
        booking_id = input("Nhập Mã lượt đặt (Booking ID): ").strip()
        if not booking_id:
            print("Lỗi: Mã lượt đặt không được để trống!")
            continue
        
        is_duplicate = False
        for bk in bookings:
            if bk["booking_id"].lower() == booking_id.lower():
                is_duplicate = True
                break
        if is_duplicate:
            print("Lỗi: Mã lượt đặt này đã tồn tại!")
            continue
        break

    room_name = input("Nhập Tên phòng họp: ").strip()
    booked_by = input("Nhập Tên người/Phòng ban đặt: ").strip()

    while True:
        try:
            start_time = int(input("Nhập Giờ bắt đầu (0-24): "))
            end_time = int(input("Nhập Giờ kết thúc (0-24): "))
            
            if not (0 <= start_time <= 24 and 0 <= end_time <= 24):
                print("Lỗi: Giờ phải nằm trong khoảng từ 0 đến 24.")
            elif end_time <= start_time:
                print("Lỗi: Giờ kết thúc phải lớn hơn giờ bắt đầu.")
            else:
                break
        except ValueError:
            print("Lỗi: Vui lòng nhập số nguyên hợp lệ.")

    duration = end_time - start_time
    bookings.append({
        "booking_id": booking_id,
        "room_name": room_name,
        "booked_by": booked_by,
        "start_time": start_time,
        "end_time": end_time,
        "duration": duration,
        "category": tracking_time_category(duration)
    })
    print("Đăng ký đặt phòng thành công.")

def update_booking():
    print("\n--- CẬP NHẬT THÔNG TIN LỊCH HẸN ---")
    booking_id = input("Nhập Mã lượt đặt cần cập nhật: ").strip()
    
    target = None
    for bk in bookings:
        if bk["booking_id"].lower() == booking_id.lower():
            target = bk
            break

    if target is None:
        print("Không tìm thấy mã lượt đặt này trên hệ thống.")
        return


    new_room = input(f"Nhập Tên phòng mới ({target['room_name']}): ").strip()

    try:
        inp_st = input(f"Nhập Giờ bắt đầu mới ({target['start_time']}): ").strip()
        inp_et = input(f"Nhập Giờ kết thúc mới ({target['end_time']}): ").strip()
        
        st = int(inp_st) if inp_st else target['start_time']
        et = int(inp_et) if inp_et else target['end_time']

        if 0 <= st <= 24 and 0 <= et <= 24 and et > st:
            if new_room:
                target['room_name'] = new_room
            target['start_time'] = st
            target['end_time'] = et
            target['duration'] = et - st
            target['category'] = tracking_time_category(target['duration'])
            print("Cập nhật thông tin thành công.")
        else:
            print("Lỗi: Thời gian không hợp lệ (Giờ kết thúc phải lớn hơn giờ bắt đầu và trong khoảng 0-24). Thay đổi bị hủy bỏ.")
    except ValueError:
        print("Lỗi: Vui lòng nhập số nguyên hợp lệ.")

def delete_booking():
    print("\n--- HỦY/XÓA LỊCH ĐẶT PHÒNG ---")
    booking_id = input("Nhập Mã lượt đặt muốn xóa: ").strip()
    
    target = None
    for bk in bookings:
        if bk["booking_id"].lower() == booking_id.lower():
            target = bk
            break

    if target is None:
        print("Không tìm thấy mã lượt đặt.")
        return

    confirm = input("Bạn có chắc chắn muốn hủy lịch này không? (Y/N): ").strip().upper()
    if confirm == 'Y':
        bookings.remove(target)
        print("Đã xóa lịch đặt phòng ra khỏi hệ thống.")
    else:
        print("Hủy thao tác. Lịch đặt phòng vẫn giữ nguyên.")

def search_bookings():
    print("\n--- TÌM KIẾM LỊCH ĐẶT PHÒNG ---")
    print("1. Tìm chính xác theo Mã Booking ID")
    print("2. Tìm gần đúng theo Tên phòng họp")
    choice = input("Nhập lựa chọn của bạn (1-2): ").strip()

    results = []
    if choice == "1":
        id_query = input("Nhập đúng Mã Booking ID: ").strip()
        results = [b for b in bookings if b["booking_id"].lower() == id_query.lower()]
    elif choice == "2":
        name_query = input("Nhập từ khóa Tên phòng họp: ").strip()
        results = [b for b in bookings if name_query.lower() in b["room_name"].lower()]
    else:
        print("Lựa chọn không hợp lệ.")
        return

    if not results:
        print("Không tìm thấy kết quả phù hợp.")
    else:
        for bk in results:
            print(f"[{bk['booking_id']}] - {bk['room_name']} - {bk['booked_by']} ({bk['start_time']}h-{bk['end_time']}h) -> {bk['category']}")

def view_statistics():
    print("\n--- THỐNG KÊ MẬT ĐỘ SỬ DỤNG PHÒNG ---")
    stats = {"Ngắn": 0, "Tiêu chuẩn": 0, "Dài": 0, "Quá tải (Cần xem xét lại)": 0}
    for bk in bookings:
        cat = bk["category"]
        if cat in stats:
            stats[cat] += 1
            
    for k, v in stats.items():
        print(f"- {k}: {v} cuộc họp")

def main_menu():
    while True:
        print("\n--- HỆ THỐNG QUẢN LÝ ĐẶT PHÒNG HỌP ---")
        print("1. Hiển thị danh sách | 2. Đăng ký mới | 3. Cập nhật | 4. Hủy/Xóa | 5. Tìm kiếm | 6. Thống kê | 7. Thoát")
        choice = input("Vui lòng chọn chức năng (1-7): ").strip()
        
        match choice:
            case "1": display_bookings()
            case "2": create_booking()
            case "3": update_booking()
            case "4": delete_booking()
            case "5": search_bookings()
            case "6": view_statistics()
            case "7": print("Cảm ơn bạn đã sử dụng hệ thống!"); sys.exit()
            case _: print("Lựa chọn không hợp lệ! Vui lòng chọn từ 1 đến 7.")

if __name__ == "__main__":
    main_menu()