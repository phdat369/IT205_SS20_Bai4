import logging
roster = [
    {
        "player_id": "P01",
        "name": "Faker",
        "role": "Mid Lane",
        "salary": 5000.0,
        "status": "Active"
    },
    {
        "player_id": "P02",
        "name": "Oner",
        "role": "Jungle",
        "salary": 3500.0,
        "status": "Active"
    },
    {
        "player_id": "P03",
        "name": "Ruler",
        "role": "ADC",
        "salary": 6000.0,
        "status": "Benched"
    }
]
logging.basicConfig(
    filename="DebugBaiRoster.txt",
    level=logging.DEBUG,
    format="%(asctime)s - %(levelname)s - %(message)s"
)
def display_roster(roster_list):
    print("\n--- ĐỘI HÌNH RIKKEI ESPORTS ---")
    if len(roster_list) == 0:
        print("Đội hình hiện đang trống.")
        return
    print(f"{'ID':<8} | {'Tên tuyển thủ':<20} | {'Vị trí':<15} | {'Lương':<12} | {'Trạng thái'}")
    print("-" * 85)
    for player in roster_list:
        try:
            status = player["status"]
        except KeyError:
            status = "Unknown"
        name = player["name"]
        if status == "Benched":
            name += " [DỰ BỊ]"
        print(
            f"{player['player_id']:<8} | "
            f"{name:<20} | "
            f"{player['role']:<15} | "
            f"{player['salary']:<12,.1f} | "
            f"{status}"
        )
    logging.info("Coach viewed the team roster.")
def sign_player(roster_list):
    print("\n--- CHIÊU MỘ TUYỂN THỦ MỚI ---")
    player_id = input("Nhập mã tuyển thủ: ").strip().upper()
    while player_id == "":
        print("Mã tuyển thủ không được để trống.")
        player_id = input("Nhập mã tuyển thủ: ").strip().upper()
    existed = False
    for player in roster_list:
        if player["player_id"] == player_id:
            existed = True
            print(f"Lỗi: Mã tuyển thủ {player_id} đã tồn tại.")
            logging.warning(f"Failed to sign player - Duplicate player ID {player_id}")
            break
    if existed is False:
        name = input("Nhập tên tuyển thủ: ").strip().title()
        role = input("Nhập vị trí thi đấu: ").strip().title()
        while True:
            try:
                salary = float(input("Nhập mức lương hàng tháng: "))
                if salary <= 0:
                    print("Lương phải là số dương. Vui lòng nhập lại.")
                    continue
                break
            except ValueError:
                print("Lương phải là số. Vui lòng nhập lại.")
                logging.warning("Failed to sign player - Invalid salary input")
        new_player = {
            "player_id": player_id,
            "name": name,
            "role": role,
            "salary": salary,
            "status": "Active"
        }
        roster_list.append(new_player)
        print(f"Thành công: Đã chiêu mộ tuyển thủ {name}.")
        logging.info(f"Signed new player {name} with salary {salary}")
def update_player_status(roster_list):
    print("\n--- CẬP NHẬT LƯƠNG & TRẠNG THÁI THI ĐẤU ---")
    player_id = input("Nhập mã tuyển thủ cần cập nhật: ").strip().upper()
    found = False
    for player in roster_list:
        if player["player_id"] == player_id:
            found = True
            print(f"\nTuyển thủ: {player['name']}")
            print(f"Vị trí: {player['role']}")
            print(f"Lương hiện tại: {player['salary']:,.1f}")
            print(f"Trạng thái hiện tại: {player['status']}")
            print("\n1. Cập nhật lương")
            print("2. Cập nhật trạng thái")
            choice = input("Chọn chức năng cập nhật (1-2): ")
            if choice == "1":
                old_salary = player["salary"]
                while True:
                    try:
                        new_salary = float(input("Nhập mức lương mới: "))
                        if new_salary <= 0:
                            print("Lương phải là số dương.")
                            continue
                        break
                    except ValueError:
                        print("Lương phải là số.")
                player["salary"] = new_salary
                print(f"Thành công: Đã cập nhật lương cho tuyển thủ {player_id}.")
                logging.info(
                    f"Updated player {player_id} salary from "
                    f"{old_salary} to {new_salary}"
                )
            elif choice == "2":
                print("\n1. Active")
                print("2. Benched")
                status_choice = input("Nhập lựa chọn trạng thái (1-2): ")
                old_status = player["status"]
                if status_choice == "1":
                    player["status"] = "Active"
                elif status_choice == "2":
                    player["status"] = "Benched"
                else:
                    print("Lựa chọn không hợp lệ.")
                    return
                print(f"Thành công: Đã cập nhật trạng thái cho tuyển thủ {player_id}.")
                logging.info(
                    f"Updated player {player_id} status from "
                    f"{old_status} to {player['status']}"
                )
            break
    if found is False:
        print(
            f"Không tìm thấy tuyển thủ mang mã {player_id}."
        )
        logging.warning(
            f"Failed to update player - Player ID {player_id} not found"
        )
def generate_payroll_report(roster_list):
    print("\n--- BÁO CÁO QUỸ LƯƠNG HÀNG THÁNG ---")
    if len(roster_list) == 0:
        print("Đội hình hiện đang trống. Tổng quỹ lương: 0.0")
        return
    total_salary = 0
    print(f"{'ID':<8} | {'Tên tuyển thủ':<15} | {'Trạng thái':<10} | {'Lương gốc':<12} | {'Lương thực nhận'}")
    print("-" * 85)
    for player in roster_list:
        try:
            if player["status"] == "Benched":
                actual_salary = player["salary"] * 0.5
            else:
                actual_salary = player["salary"]
            total_salary += actual_salary
            print(
                f"{player['player_id']:<8} | "
                f"{player['name']:<15} | "
                f"{player['status']:<10} | "
                f"{player['salary']:<12,.1f} | "
                f"{actual_salary:,.1f}"
            )
        except KeyError as error:
            print("Lỗi: Một tuyển thủ đang bị thiếu dữ liệu.")
            logging.error(f"Missing key while generating payroll report: {error}")
    print("-" * 85)
    print(f"Tổng quỹ lương hàng tháng: {total_salary:,.1f}")
    logging.info(f"Generated monthly payroll report. Total: {total_salary}")
def main():
    while True:
        choose = input("""
===== HỆ THỐNG QUẢN LÝ ĐỘI HÌNH RIKKEI ESPORTS =====
1. Xem đội hình thi đấu hiện tại
2. Chiêu mộ tuyển thủ mới
3. Cập nhật lương & Trạng thái thi đấu
4. Báo cáo quỹ lương hàng tháng
5. Thoát hệ thống
==================================================
Chọn chức năng (1-5): """)
        if choose == "1":
            display_roster(roster)
        elif choose == "2":
            sign_player(roster)
        elif choose == "3":
            update_player_status(roster)
        elif choose == "4":
            generate_payroll_report(roster)
        elif choose == "5":
            logging.info("Roster management system closed.")
            print("Chương trình kết thúc.")
            break
        else:
            print("Lựa chọn không hợp lệ.")
            logging.warning("Invalid menu choice selected")
main()