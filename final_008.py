#MÃ ĐỀ 008

def get_non_empty_string(prompt_text):
    while True:
        value = input(prompt_text).strip()
        if value:
            return value
        print("Lỗi: Giá trị không được để trống!")

def get_positive_float(prompt_text):
    while True:
        try:
            value = float(input(prompt_text))
            if value >= 0:
                return value
            print("Lỗi: Giá trị phải lớn hơn hoặc bằng 0!")
        except ValueError:
            print("Lỗi: Vui lòng nhập một số hợp lệ!")

class Vehicle:
    def __init__(self, id, vehicle_name, license_plate, base_maintenance_fee, kilometers, cost_per_km):
        self.id = id
        self.vehicle_name = vehicle_name
        self.license_plate = license_plate
        self.base_maintenance_fee = base_maintenance_fee
        self.kilometers = kilometers
        self.cost_per_km = cost_per_km
        self.total_maintenance_cost = 0
        self.maintenance_type = ""
        self.calculate_maintenance_cost()
        self.classify_maintenance()

    def calculate_maintenance_cost(self):
        self.total_maintenance_cost = self.base_maintenance_fee + (self.kilometers * self.cost_per_km)

    def classify_maintenance(self):
        if self.total_maintenance_cost < 1000000:
            self.maintenance_type = "Thấp"
        elif 1000000 <= self.total_maintenance_cost < 5000000:
            self.maintenance_type = "Trung bình"
        elif 5000000 <= self.total_maintenance_cost < 15000000:
            self.maintenance_type = "Cao"
        else:
            self.maintenance_type = "Rất cao"

class VehicleManager:
    def __init__(self):
        self.vehicles = []

    def is_id_exist(self, id):
        for vehicle in self.vehicles:
            if vehicle.id == id:
                return True
        return False

    def is_license_plate_exist(self, license_plate):
        for vehicle in self.vehicles:
            if vehicle.license_plate == license_plate:
                return True
        return False

    def show_all(self):
        if not self.vehicles:
            print("Danh sách phương tiện đang rỗng!")
            return
        
        print(f"{'Mã PT':<10} | {'Tên PT':<20} | {'Biển số':<15} | {'Phí cố định':<15} | {'Số km':<10} | {'Phí/km':<10} | {'Tổng phí':<15} | {'Phân loại':<15}")
        print("-" * 130)
        for v in self.vehicles:
            print(f"{v.id:<10} | {v.vehicle_name:<20} | {v.license_plate:<15} | {v.base_maintenance_fee:<15.0f} | {v.kilometers:<10.0f} | {v.cost_per_km:<10.0f} | {v.total_maintenance_cost:<15.0f} | {v.maintenance_type:<15}")

    def add_vehicle(self):
        while True:
            id = get_non_empty_string("Nhập mã phương tiện: ")
            if self.is_id_exist(id):
                print("Lỗi: Mã phương tiện không được trùng!")
            else:
                break

        vehicle_name = get_non_empty_string("Nhập tên phương tiện: ")

        while True:
            license_plate = get_non_empty_string("Nhập biển số xe: ")
            if self.is_license_plate_exist(license_plate):
                print("Lỗi: Biển số xe không được trùng!")
            else:
                break

        base_maintenance_fee = get_positive_float("Nhập phí bảo trì cố định: ")
        kilometers = get_positive_float("Nhập số km đã đi: ")
        cost_per_km = get_positive_float("Nhập chi phí bảo trì mỗi km: ")

        new_vehicle = Vehicle(id, vehicle_name, license_plate, base_maintenance_fee, kilometers, cost_per_km)
        self.vehicles.append(new_vehicle)
        print("Thêm phương tiện thành công!")

    def update_vehicle(self):
        id = input("Nhập mã phương tiện cần cập nhật: ").strip()
        target_vehicle = None
        for vehicle in self.vehicles:
            if vehicle.id == id:
                target_vehicle = vehicle
                break

        if not target_vehicle:
            print("Không tìm thấy phương tiện cần cập nhật!")
            return

        print("Cập nhật thông tin phương tiện:")
        target_vehicle.base_maintenance_fee = get_positive_float("Nhập phí bảo trì cố định mới: ")
        target_vehicle.kilometers = get_positive_float("Nhập số km đã đi mới: ")
        target_vehicle.cost_per_km = get_positive_float("Nhập chi phí bảo trì mỗi km mới: ")

        target_vehicle.calculate_maintenance_cost()
        target_vehicle.classify_maintenance()
        print("Cập nhật phương tiện thành công!")

    def delete_vehicle(self):
        id = input("Nhập mã phương tiện cần xóa: ").strip()
        target_index = -1
        for index, vehicle in enumerate(self.vehicles):
            if vehicle.id == id:
                target_index = index
                break

        if target_index == -1:
            print("Không tìm thấy phương tiện cần xóa!")
            return

        while True:
            confirm = input("Bạn có chắc muốn xóa phương tiện này không? (Y/N): ").strip().lower()
            if confirm in ['y', 'yes']:
                self.vehicles.pop(target_index)
                print("Xóa phương tiện thành công!")
                break
            elif confirm in ['n', 'no']:
                print("Đã hủy thao tác xóa!")
                break
            else:
                print("Lựa chọn không hợp lệ!")

    def search_vehicle(self):
        keyword = input("Nhập từ khóa tìm kiếm: ").strip().lower()
        found_vehicles = []
        
        for vehicle in self.vehicles:
            if keyword in vehicle.vehicle_name.lower() or keyword in vehicle.license_plate.lower():
                found_vehicles.append(vehicle)

        if not found_vehicles:
            print("Không tìm thấy phương tiện phù hợp!")
            return

        print(f"{'Mã PT':<10} | {'Tên PT':<20} | {'Biển số':<15} | {'Phí cố định':<15} | {'Số km':<10} | {'Phí/km':<10} | {'Tổng phí':<15} | {'Phân loại':<15}")
        print("-" * 130)
        for v in found_vehicles:
             print(f"{v.id:<10} | {v.vehicle_name:<20} | {v.license_plate:<15} | {v.base_maintenance_fee:<15.0f} | {v.kilometers:<10.0f} | {v.cost_per_km:<10.0f} | {v.total_maintenance_cost:<15.0f} | {v.maintenance_type:<15}")

def display_menu():
    print("""================ MENU ================
1. Hiển thị danh sách phương tiện
2. Thêm phương tiện mới
3. Cập nhật phương tiện
4. Xóa phương tiện
5. Tìm kiếm phương tiện
6. Thoát
=====================================
""")

def main():
    manager = VehicleManager()
    while True:
        display_menu()
        choice = input("Nhập lựa chọn của bạn: ").strip()
        
        match choice:
            case '1':
                manager.show_all()
            case '2':
                manager.add_vehicle()
            case '3':
                manager.update_vehicle()
            case '4':
                manager.delete_vehicle()
            case '5':
                manager.search_vehicle()
            case '6':
                print("Cảm ơn bạn đã sử dụng hệ thống quản lý phương tiện!")
                break
            case _:
                print("Lỗi: Lựa chọn không hợp lệ, vui lòng nhập lại!")

if __name__ == "__main__":
    main()
