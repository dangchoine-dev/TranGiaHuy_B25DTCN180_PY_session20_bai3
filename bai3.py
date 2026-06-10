matches = [
    {
        "match_id": "M01",
        "team_a": "T1",
        "team_b": "GenG",
        "score_a": 2,
        "score_b": 1,
        "status": "Completed"
    },
    {
        "match_id": "M02",
        "team_a": "JDG",
        "team_b": "BLG",
        "score_a": 0,
        "score_b": 0,
        "status": "Pending"
    }
]
def display_matches(match_list):
    print("--- LỊCH THI ĐẤU ---")

    if len(match_list) == 0:
        print("Chưa có trận đấu nào")
    else:
        for match in match_list:
            print(
                f"{match['match_id']} | "
                f"{match['team_a']} vs {match['team_b']} | "
                f"{match['score_a']}-{match['score_b']} | "
                f"{match['status']}"
            )
def add_match(match_list):
    print("--- THÊM TRẬN ĐẤU ---")
    match_id = input("Nhập mã trận: ").strip()
    for match in match_list:
        if match["match_id"] == match_id:
            print("Mã trận đã tồn tại")
            return
    team_a = input("Nhập đội A: ").strip()
    team_b = input("Nhập đội B: ").strip()
    new_match = {
        "match_id": match_id,
        "team_a": team_a,
        "team_b": team_b,
        "score_a": 0,
        "score_b": 0,
        "status": "Pending"
    }
    match_list.append(new_match)
    print("Thêm thành công")
def update_score(match_list):
    print("--- CẬP NHẬT TỶ SỐ ---")
    match_id = input("Nhập mã trận: ").strip()
    for match in match_list:
        if match["match_id"] == match_id:
            try:
                score_a = int(input("Điểm đội A: "))
                score_b = int(input("Điểm đội B: "))
            except:
                print("Điểm phải là số")
                return
            match["score_a"] = score_a
            match["score_b"] = score_b
            match["status"] = "Completed"
            print("Cập nhật thành công")
            return
    print("Không tìm thấy trận đấu")
def generate_report(match_list):
    print("--- BÁO CÁO ---")
    total = 0
    for match in match_list:
        if match["status"] == "Completed":
            total += 1
            if match["score_a"] > match["score_b"]:
                winner = match["team_a"]
            elif match["score_b"] > match["score_a"]:
                winner = match["team_b"]
            else:
                winner = "Hòa"
            print(
                f"{match['match_id']} - "
                f"{winner}"
            )
    print("Số trận hoàn thành:", total)
while True:
    choice = input("""
===== HỆ THỐNG QUẢN LÝ GIẢI ĐẤU =====
1. Hiển thị trận đấu
2. Thêm trận đấu
3. Cập nhật tỷ số
4. Báo cáo
5. Thoát

Nhập lựa chọn:
""")
    match choice:
        case "1":
            display_matches(matches)
        case "2":
            add_match(matches)
        case "3":
            update_score(matches)
        case "4":
            generate_report(matches)
        case "5":
            print("Thoát chương trình")
            break
        case _:
            print("Lựa chọn không hợp lệ")