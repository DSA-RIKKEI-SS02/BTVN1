def parse_hour(text):
    """Đọc chuỗi thời gian dạng 'HH:MM' và trả về giờ (0-23) nếu hợp lệ, ngược lại trả về None."""
    if not isinstance(text, str):
        return None
    
    # Xóa khoảng trắng hai đầu (Bẫy 1)
    s = text.strip()
    
    # Kiểm tra độ dài phải đúng 5 ký tự và ký tự giữa là dấu ':' (Bẫy 2)
    if len(s) != 5 or s[2] != ":":
        return None
        
    hour_str = s[:2]
    min_str = s[3:]
    
    # Đảm bảo cả giờ và phút đều là 2 chữ số (tránh trường hợp dấu '+'/'-' hoặc chữ cái)
    if not (hour_str.isdigit() and min_str.isdigit()):
        return None
        
    hour = int(hour_str)
    minute = int(min_str)
    
    # Kiểm tra miền giá trị hợp lệ của giờ (00-23) và phút (00-59)
    if 0 <= hour <= 23 and 0 <= minute <= 59:
        return hour
    return None


def count_by_hour(times):
    """Đếm số đơn hàng theo từng khung giờ (0-23) và đếm số dòng lỗi.
    Độ phức tạp thời gian: O(n), Bộ nhớ phụ: O(1) do mảng counts cố định 24 phần tử.
    """
    # Khởi tạo 24 ô đếm ứng với 24 khung giờ (bộ nhớ phụ O(1))
    counts = [0] * 24
    invalid_count = 0
    
    # Duyệt danh sách đúng 1 lần - O(n)
    for t in times:
        h = parse_hour(t)
        if h is None:
            invalid_count += 1
        else:
            counts[h] += 1
            
    return counts, invalid_count


def peak_hour_message(times):
    """Trả về thông báo khung giờ cao điểm cho người bán."""
    counts, invalid_count = count_by_hour(times)
    
    max_orders = 0
    peak_h = -1
    
    # Duyệt cố định 24 giờ từ 0 đến 23 -> O(1)
    for h in range(24):
        # Dùng dấu '>' nghiêm ngặt để giữ lại khung giờ sớm hơn khi bằng nhau (Bẫy 3)
        if counts[h] > max_orders:
            max_orders = counts[h]
            peak_h = h
            
    # Trường hợp không có đơn hàng hợp lệ nào (Bẫy 5)
    if max_orders == 0:
        return f"Chưa có đơn hàng hợp lệ. Bỏ qua {invalid_count} dòng lỗi."
        
    # Định dạng giờ 2 chữ số với :02d (Bẫy 4)
    return f"Giờ cao điểm: {peak_h:02d}:00 - {peak_h:02d}:59 ({max_orders} đơn). Bỏ qua {invalid_count} dòng lỗi."


if __name__ == "__main__":
    # Kịch bản chạy thử theo đề bài
    print(f'parse_hour(" 09:05 "): {parse_hour(" 09:05 ")} | parse_hour("24:10"): {parse_hour("24:10")}')
    
    sample_times = ["20:15", " 09:05 ", "20:47", "13:30", "24:10", "21:02", "07:60", "ab:cd", "20:00"]
    counts, err = count_by_hour(sample_times)
    print(f"Số đơn lúc 20 giờ: {counts[20]} | số dòng lỗi: {err}")
    print(peak_hour_message(sample_times))
    
    # Test Bẫy 3: Hai khung giờ bằng nhau
    print(peak_hour_message(["13:10", "08:00", "13:55", "08:30"]))
    
    # Test Bẫy 4: Giờ 0 (một chữ số)
    print(peak_hour_message(["00:15", "00:45"]))
    
    # Test Bẫy 5: Toàn dòng lỗi và danh sách rỗng
    print(peak_hour_message(["25:00", "abc"]))
    print(peak_hour_message([]))
