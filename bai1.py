# # Thông tin sản phẩm ban đầu
# product_info = ("SP001", "Áo polo nam", "Size L", 299000)

# # Lấy mã sản phẩm
# product_code = product_info[1]

# # Lấy tên sản phẩm
# product_name = product_info[2]

# # Đếm số lượng thông tin sản phẩm
# product_length = product_info.length()

# # Cập nhật giá bán
# product_info[3] = 279000

# print("Mã sản phẩm:", product_code)
# print("Tên sản phẩm:", product_name)
# print("Số lượng thông tin sản phẩm:", product_length)
# print("Thông tin sản phẩm sau cập nhật:", product_info)

'''
Tuple product_info ban đầu có bao nhiêu phần tử?
có 4 phần tử

Phần tử "SP001" đang nằm ở index nào?
nằm ở index 0

Vì sao dòng sau lấy sai mã sản phẩm?
product_code = product_info[1]
vì index 1 trỏ đến phần tử thứ 2 trong tuple

Phần tử "Áo polo nam" đang nằm ở index nào?
ở index 1

Vì sao dòng sau lấy sai tên sản phẩm?
product_name = product_info[2]
vì index 2 trỏ đến giá trị "Size L"

Vì sao dòng sau gây lỗi?
product_length = product_info.length()
vì kiểu dữ liệu tuple ko có length()

Muốn đếm số phần tử trong tuple, cần dùng hàm nào?
sử dụng hàm len()

Vì sao dòng sau không hợp lệ?
product_info[3] = 279000\
vì tuple là kiểu dữ liệu bất biến ko cho phép thay đổi
'''

#sửa code
product_info = ("SP001", "Áo polo nam", "Size L", 299000)

product_code = product_info[0]
product_name = product_info[1]
product_length = len(product_info)

product_info_new = (product_info[0], product_info[1], product_info[2], 279000)

print("mã sản phẩm:", product_code)
print("tên sản phẩm:", product_name)
print("số lượng thông tin sản phẩm:", product_length)
print("thông tin sản phẩm sau cập nhật:", product_info_new)