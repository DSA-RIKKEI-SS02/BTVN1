from khung_gio import parse_hour, count_by_hour, peak_hour_message

def run_tests():
    # 1. Test parse_hour chuẩn và Bẫy 1 (khoảng trắng)
    assert parse_hour("20:15") == 20
    assert parse_hour(" 09:05 ") == 9
    assert parse_hour("00:00") == 0
    assert parse_hour("23:59") == 23

    # 2. Test Bẫy 2 (dữ liệu lỗi)
    for bad in ["24:10", "07:60", "9:05", "ab:cd", "", "12:5", "123:4", "-1:00", "12:00:00"]:
        assert parse_hour(bad) is None, f"Lỗi với input: {bad}"

    # 3. Test count_by_hour
    data = ["20:15", " 09:05 ", "20:47", "13:30", "24:10", "21:02", "07:60", "ab:cd", "20:00"]
    counts, err = count_by_hour(data)
    assert len(counts) == 24
    assert counts[20] == 3
    assert counts[9] == 1
    assert err == 3

    # 4. Test Bẫy 3 (Bằng nhau chọn giờ sớm hơn)
    assert peak_hour_message(["13:10", "08:00", "13:55", "08:30"]) == \
        "Giờ cao điểm: 08:00 - 08:59 (2 đơn). Bỏ qua 0 dòng lỗi."

    # 5. Test Bẫy 4 (Hiển thị giờ 00)
    assert peak_hour_message(["00:10", "00:20"]) == \
        "Giờ cao điểm: 00:00 - 00:59 (2 đơn). Bỏ qua 0 dòng lỗi."

    # 6. Test Bẫy 5 (Không có đơn hợp lệ / rỗng)
    assert peak_hour_message(["24:00", "xyz"]) == \
        "Chưa có đơn hàng hợp lệ. Bỏ qua 2 dòng lỗi."
    assert peak_hour_message([]) == \
        "Chưa có đơn hàng hợp lệ. Bỏ qua 0 dòng lỗi."

    print("TẤT CẢ 6 MỤC KIỂM TRA ĐỀU ĐẠT (PASSED)!")

if __name__ == "__main__":
    run_tests()
