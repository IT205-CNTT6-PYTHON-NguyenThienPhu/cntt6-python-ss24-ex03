# Phần 1: phân tích
# 1. Thuộc tính point_value_vnd phải làm biến lớp (Class Attribute) vì tỷ giá này dùng chung cho toàn bộ hệ thống quán. 
# Nếu bỏ vào __init__ bằng self, biến này sẽ thành của riêng từng thẻ. Lúc sếp yêu cầu đổi tỷ giá ở chức năng 5, code sẽ phải lặp qua danh sách hàng ngàn thẻ để cập nhật từng cái một,
# vừa chạy chậm vừa dễ bị lỗi đồng bộ dữ liệu.
# 2. Hàm is_valid_card_id dùng @staticmethod vì mình cần kiểm tra mã thẻ có đúng chuẩn "RCxx" hay không từ đầu
# trước khi thẻ được tạo ra. Nếu bắt buộc phải tạo thẻ xong rồi mới gọi hàm check thì rất vô lý và làm tốn bộ nhớ hệ thống.
# 3. Đóng gói bằng Name Mangling (__points) giúp khóa cứng biến này lại. Thu ngân không thể gọi trực tiếp lệnh gán kiểu card.points = 10000 để tự ý bơm điểm gian lận. 
# Số điểm chỉ có thể thay đổi một cách an toàn và đúng quy trình thông qua 2 hàm nghiệp vụ là mua hàng và đổi ưu đãi.


# Phần 2. Code
class MemberCard:
    point_value_vnd = 1000
    def __init__(self, card_id, name):
        self.card_id = card_id
        self.name = name.title()
        self.__points = 0
        self.__tier = "Standard"

    @property
    def points(self):
        return self.__points

    @property
    def tier(self):
        return self.__tier

    @staticmethod
    def is_valid_card_id(card_id):
        if len(card_id) == 4 and card_id.startswith("RC") and card_id[2:].isdigit():
            return True
        return False

    @classmethod
    def update_point_value(cls, new_value):
        cls.point_value_vnd = new_value

    def earn_points(self, bill_amount):
        pts = bill_amount // 10000
        self.__points += pts
        if self.__points >= 100:
            self.__tier = "VIP"
        return pts

    def redeem_points(self, points_to_use):
        if 0 < points_to_use <= self.__points:
            self.__points -= points_to_use
            discount = points_to_use * MemberCard.point_value_vnd
            return discount
        return -1


cards_database = []

the_1 = MemberCard("RC01", "Nguyen Van A")
the_1.earn_points(1500000)
cards_database.append(the_1)

the_2 = MemberCard("RC02", "Tran Thi B")
the_2.earn_points(200000)
cards_database.append(the_2)

while True:
    print("===== HỆ THỐNG THẺ THÀNH VIÊN RIKKEI COFFEE =====")
    print("1. Xem danh sách thẻ thành viên")
    print("2. Đăng ký thẻ mới")
    print("3. Khách mua hàng (Tích điểm)")
    print("4. Khách dùng điểm (Đổi ưu đãi)")
    print("5. Cập nhật tỷ giá quy đổi điểm (Hệ thống)")
    print("6. Thoát chương trình")
    print("======================================================")
    
    try:
        chon = int(input("Chọn chức năng (1-6): "))
    except:
        continue
    if chon == 1:
        for card in cards_database:
            print(f"Mã: {card.card_id} | Tên: {card.name} | Điểm: {card.points} | Hạng: {card.tier}")  
    elif chon == 2:
        print("--- ĐĂNG KÝ THẺ THÀNH VIÊN MỚI ---")
        ma = input("Nhập mã thẻ: ")     
        trung_ma = False
        for card in cards_database:
            if card.card_id == ma:
                trung_ma = True
                break
                
        if trung_ma:
            print("Mã thẻ đã tồn tại trong hệ thống!\nVui lòng kiểm tra lại.")
        elif not MemberCard.is_valid_card_id(ma):
            print("Mã thẻ không hợp lệ! Vui lòng nhập đúng định dạng RCxx.")
        else:
            ten = input("Nhập tên khách hàng: ")
            the_moi = MemberCard(ma, ten)
            cards_database.append(the_moi)
            print("Đăng ký thẻ thành viên thành công!")
            print(f"Mã thẻ: {the_moi.card_id}")
            print(f"Tên khách hàng: {the_moi.name}")
            print(f"Điểm ban đầu: {the_moi.points}")
            print(f"Hạng thẻ: {the_moi.tier}")

    elif chon == 3:
        print("--- KHÁCH MUA HÀNG - TÍCH ĐIỂM ---")
        ma = input("Nhập mã thẻ: ")
        
        the_tim_thay = None
        for card in cards_database:
            if card.card_id == ma:
                the_tim_thay = card
                break
                
        if the_tim_thay:
            tien = int(input("Nhập tổng tiền hóa đơn: "))
            hang_cu = the_tim_thay.tier
            diem_cong = the_tim_thay.earn_points(tien)
            
            print(f"Khách hàng: {the_tim_thay.name}")
            print(f"Hóa đơn: {tien:,} VNĐ")
            print(f"Số điểm được tích: {diem_cong}")
            print(f"Tổng điểm hiện tại: {the_tim_thay.points}")
            
            if hang_cu == "Standard" and the_tim_thay.tier == "VIP":
                print("Chúc mừng! Khách hàng đã được nâng hạng lên VIP.")
            print(f"Hạng thẻ hiện tại: {the_tim_thay.tier}")
        else:
            print("Không tìm thấy thẻ!")
    elif chon == 4:
        print("--- KHÁCH DÙNG ĐIỂM - ĐỔI ƯU ĐÃI ---")
        print(f"Tỷ giá hiện tại là:\n1 điểm = {MemberCard.point_value_vnd:,} VNĐ")
        ma = input("Nhập mã thẻ: ")       
        the_tim_thay = None
        for card in cards_database:
            if card.card_id == ma:
                the_tim_thay = card
                break
        if the_tim_thay:
            diem_tieu = int(input("Nhập số điểm muốn sử dụng: "))
            tien_giam = the_tim_thay.redeem_points(diem_tieu)    
            if tien_giam != -1:
                print(f"Đã trừ {diem_tieu} điểm.")
                print(f"Khách hàng được giảm giá {tien_giam:,} VNĐ vào hóa đơn!")
                print(f"Số điểm còn lại: {the_tim_thay.points}")
                print(f"Hạng thẻ hiện tại: {the_tim_thay.tier}")
            else:
                print("Không thể đổi điểm!")
                print("Số điểm muốn sử dụng vượt quá số điểm hiện có.")
                print(f"Điểm hiện tại của khách: {the_tim_thay.points}")
                print("Điểm cũ được giữ nguyên:")
                print(f"Số điểm sau giao dịch: {the_tim_thay.points}")
        else:
            print("Không tìm thấy thẻ!")
    elif chon == 5:
        print("--- CẬP NHẬT TỶ GIÁ QUY ĐỔI ĐIỂM ---")
        print(f"Tỷ giá hiện tại: 1 điểm = {MemberCard.point_value_vnd:,} VNĐ")
        gia_moi = int(input("Nhập tỷ giá mới cho 1 điểm: "))
        MemberCard.update_point_value(gia_moi)
        print("Cập nhật tỷ giá thành công!")
        print(f"Tỷ giá mới: 1 điểm = {MemberCard.point_value_vnd:,} VNĐ")

    elif chon == 6:
        print("Cảm ơn bạn đã sử dụng hệ thống thẻ thành viên Rikkei Coffee!")
        break