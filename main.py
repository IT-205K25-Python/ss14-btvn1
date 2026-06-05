# (1) Phân tích lỗi Hãy trả lời các câu hỏi sau:
#
# Quan sát dòng gọi hàm: calculate_final_price(100000, 15000, 0.1). Theo định nghĩa hàm ban đầu, giá trị 15000 đang được gán cho tham số nào? Giá trị 0.1 đang được gán cho tham số nào?
# Giá trị 15000 đang gán cho tham số discount và 0.1 đang được gán cho tham số shipping_fee

# Việc gán sai tham số ở câu 1 đã dẫn đến công thức toán học bị sai lệch như thế nào khiến kết quả in ra là một số âm? (Gợi ý: giải thích phép nhân đang diễn ra).
# Phép tính đang diễn ra là: total = price - (price * discount) + shipping_fee khi thay số vô là
# total = 100000 - (100000 * 15000) + 0.1 = -1499900000.1 thì phép toán bị sai do sai thứ tự tham số

# Vì sao dòng lệnh final_payment = order_total + 5000 lại gây ra lỗi TypeError?
# Dòng final_payment bị lỗi TypeError là do biến order_total đang gán cho một hàm đang không return nghĩa là giá trị trả về là none nên dòng đó phép tính thực hiện bởi none + 5000 thì ra lỗi kiểu là đúng

# Biến order_total đang mang giá trị gì? Tại sao nó lại mang giá trị đó?
# order_total đang mang giá trị none. vì nó đang chứa một hàm chưa trả về giá trị nên có giá trị mặc định là none

# Sự khác biệt giữa việc dùng print(total) và return total trong một hàm là gì?
# print(total) chỉ đơn giản là in ra một giá trị của biến total nhưng khi return total thì nó sẽ trả một giá trị được gọi là giá trị trả về và có thể được gán vào 1 biến và sử dụng.

# Cần sửa đổi hàm calculate_final_price như thế nào để biến order_total nhận được kết quả tính toán chính xác thay vì gây lỗi?
# Cần bỏ đi dòng print và thay bằng dòng return total

# (2) Sửa lỗi Viết lại source code đúng chuẩn. Đảm bảo hệ thống hoạt động chính xác theo yêu cầu:
# Truyền đúng thứ tự tham số.
# Hàm trả về được kết quả.
# Console in ra đúng 1 dòng duy nhất: Khách hàng cần thanh toán: 110000.0

# Hàm tính tổng tiền đơn hàng
def calculate_final_price(price, discount, shipping_fee):
    total = price - (price * discount) + shipping_fee
    return total
    # Hàm đang kết thúc tại đây

# Đơn hàng mua áo thun: Giá 100000, giảm giá 10% (0.1), phí ship 15000
# Gọi hàm để tính tiền
order_total = calculate_final_price(100000, 0.1, 15000)

# Hệ thống cộng thêm 5000 phí đóng gói vào tổng tiền đơn hàng
final_payment = order_total + 5000

print("Khách hàng cần thanh toán:", final_payment)
