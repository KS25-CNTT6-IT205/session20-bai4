import logging
import sys
import os

current_dir = os.path.dirname(os.path.abspath(__file__))
log_path = os.path.join(current_dir, 'roster_app.log')

logging.basicConfig(
    filename=log_path,
    level=logging.INFO,
    format='[%(asctime)s] - [%(levelname)s] - %(message)s',
    datefmt='%Y-%m-%d %H:%M:%S'
)

roster = [
    {"player_id": "P01", "name": "Faker", "role": "Mid Lane", "salary": 5000.0, "status": "Active"},
    {"player_id": "P02", "name": "Oner", "role": "Jungle", "salary": 3500.0, "status": "Active"},
    {"player_id": "P03", "name": "Ruler", "role": "ADC", "salary": 6000.0, "status": "Benched"}
]

def display_roster(roster_list):
    logging.info("Coach viewed the team roster.")
    if not roster_list:
        print("Đội hình hiện đang trống.")
        return

    print("\n--- ĐỘI HÌNH RIKKEI ESPORTS ---")
    print(f"{'ID':<8} | {'Tên tuyển thủ':<20} | {'Vị trí':<15} | {'Lương':<12} | {'Trạng thái'}")
    print("-" * 80)
    for player in roster_list:
        status = player.get("status", "Unknown")
        name_display = f"{player['name']} [DỰ BỊ]" if status == "Benched" else player['name']
        salary_display = f"{player.get('salary', 0):,.1f}"
        
        print(f"{player['player_id']:<8} | {name_display:<20} | {player.get('role', ''):<15} | {salary_display:<12} | {status}")

def sign_player(roster_list):
    print("\n--- CHIÊU MỘ TUYỂN THỦ MỚI ---")
    player_id = input("Nhập mã tuyển thủ: ").strip().upper()
    
    if any(p['player_id'] == player_id for p in roster_list):
        print(f"\nLỗi: Mã tuyển thủ {player_id} đã tồn tại.")
        logging.warning(f"Failed to sign player - Duplicate player ID {player_id}")
        return

    name = input("Nhập tên tuyển thủ: ").strip()
    role = input("Nhập vị trí thi đấu: ").strip()
    
    while True:
        try:
            salary_input = input("Nhập mức lương hàng tháng: ").strip()
            salary = float(salary_input)
            if salary <= 0:
                print("\nLương phải là số dương. Vui lòng nhập lại.")
                continue
            break
        except ValueError:
            print("\nLương phải là số. Vui lòng nhập lại.")
            logging.warning("Failed to sign player - Invalid salary input")

    new_player = {
        "player_id": player_id,
        "name": name,
        "role": role,
        "salary": salary,
        "status": "Active"
    }
    roster_list.append(new_player)
    print(f"\nThành công: Đã chiêu mộ tuyển thủ {name}.")
    logging.info(f"Signed new player {name} with salary {salary}")

def update_player_status(roster_list):
    print("\n--- CẬP NHẬT LƯƠNG & TRẠNG THÁI THI ĐẤU ---")
    player_id = input("Nhập mã tuyển thủ cần cập nhật: ").strip().upper()
    
    target_player = next((p for p in roster_list if p['player_id'] == player_id), None)
    
    if not target_player:
        print(f"\nKhông tìm thấy tuyển thủ mang mã {player_id}.")
        logging.warning(f"Failed to update player - Player ID {player_id} not found")
        return

    print(f"\nTuyển thủ: {target_player['name']}")
    print(f"Vị trí: {target_player['role']}")
    print(f"Lương hiện tại: {target_player['salary']:,.1f}")
    print(f"Trạng thái hiện tại: {target_player.get('status', 'Unknown')}")
    
    print("\nBạn muốn cập nhật:")
    print("1. Cập nhật lương")
    print("2. Cập nhật trạng thái thi đấu")
    choice = input("Chọn chức năng cập nhật (1-2): ").strip()
    
    if choice == '1':
        while True:
            try:
                new_salary = float(input("Nhập mức lương mới: "))
                if new_salary <= 0:
                    print("Lương phải là số dương.")
                    continue
                old_salary = target_player['salary']
                target_player['salary'] = new_salary
                print(f"\nThành công: Đã cập nhật lương cho tuyển thủ {player_id}.")
                logging.info(f"Updated player {player_id} salary from {old_salary} to {new_salary}")
                break
            except ValueError:
                print("Lương không hợp lệ. Vui lòng nhập số.")
    elif choice == '2':
        print("\nChọn trạng thái mới:")
        print("1. Active")
        print("2. Benched")
        status_choice = input("Nhập lựa chọn trạng thái (1-2): ").strip()
        if status_choice == '1':
            target_player['status'] = "Active"
            print(f"\nThành công: Đã cập nhật trạng thái cho tuyển thủ {player_id}.")
            logging.info(f"Updated player {player_id} status to Active")
        elif status_choice == '2':
            target_player['status'] = "Benched"
            print(f"\nThành công: Đã cập nhật trạng thái cho tuyển thủ {player_id}.")
            logging.info(f"Updated player {player_id} status to Benched")
        else:
            print("\nLựa chọn không hợp lệ.")
    else:
        print("\nLựa chọn không hợp lệ.")

def calculate_actual_pay(player_dict):
    if "salary" not in player_dict:
        raise KeyError("salary")
        
    base_salary = player_dict["salary"]
    status = player_dict.get("status", "Unknown")
    
    if status == "Benched":
        return base_salary * 0.5
    return base_salary

def generate_payroll_report(roster_list):
    print("\n--- BÁO CÁO QUỸ LƯƠNG HÀNG THÁNG ---")
    
    if not roster_list:
        print("Đội hình hiện đang trống. Tổng quỹ lương: 0.0")
        return

    print(f"{'ID':<8} | {'Tên tuyển thủ':<15} | {'Trạng thái':<10} | {'Lương gốc':<12} | {'Lương thực nhận'}")
    print("-" * 80)
    
    total_payroll = 0.0
    for player in roster_list:
        try:
            actual_pay = calculate_actual_pay(player)
            base_salary = player['salary']
            status = player.get('status', 'Unknown')
            
            print(f"{player['player_id']:<8} | {player['name']:<15} | {status:<10} | {base_salary:<12,.1f} | {actual_pay:,.1f}")
            total_payroll += actual_pay
            
        except KeyError as e:
            print(f"Lỗi: Một tuyển thủ đang bị thiếu dữ liệu.")
            print("-" * 80)
            print(f"Tổng quỹ lương hàng tháng: 0.0")
            logging.error(f"Missing key while generating payroll report: {e}")
            return 

    print("-" * 80)
    print(f"Tổng quỹ lương hàng tháng: {total_payroll:,.1f}")
    logging.info(f"Generated monthly payroll report. Total: {total_payroll}")

def main_menu():
    while True:
        print("\n===== HỆ THỐNG QUẢN LÝ ĐỘI HÌNH RIKKEI ESPORTS =====")
        print("1. Xem đội hình thi đấu hiện tại")
        print("2. Chiêu mộ tuyển thủ mới")
        print("3. Cập nhật lương & Trạng thái thi đấu")
        print("4. Báo cáo quỹ lương hàng tháng")
        print("5. Thoát hệ thống")
        print("==================================================")
        
        choice = input("Chọn chức năng (1-5): ").strip()
        
        if choice == '1':
            display_roster(roster)
        elif choice == '2':
            sign_player(roster)
        elif choice == '3':
            update_player_status(roster)
        elif choice == '4':
            generate_payroll_report(roster)
        elif choice == '5':
            print("Đang thoát hệ thống...")
            logging.info("System shutdown.")
            sys.exit(0)
        else:
            print("Lựa chọn không hợp lệ, vui lòng chọn từ 1-5.")

main_menu()