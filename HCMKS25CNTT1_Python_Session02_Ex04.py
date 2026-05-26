# (1) Phân tích
# Input
# age → tuổi (int)
# blood_pressure → huyết áp (int)
# blood_sugar → đường huyết (int)

# Output
# "ĐỦ ĐIỀU KIỆN PHẪU THUẬT"
# "TỪ CHỐI PHẪU THUẬT"
# "Dữ liệu nhập vào không hợp lệ"


# Hai cách làm
# 1. Flat Logic
# if age < 0 or blood_pressure < 0 or blood_sugar < 0:
#     print("Dữ liệu không hợp lệ")

# elif age < 75 and 90 <= blood_pressure <= 140 and blood_sugar < 150:
#     print("ĐỦ ĐIỀU KIỆN")

# else:
#     print("TỪ CHỐI")

# Ưu
# Ngắn gọn.
# Dễ viết.
# Nhược
# Báo lỗi chung chung.


# 2. Nested If
# if age < 0 or blood_pressure < 0 or blood_sugar < 0:
#     print("Dữ liệu không hợp lệ")

# else:
#     if age >= 75:
#         print("Từ chối do tuổi")

#     elif blood_pressure < 90 or blood_pressure > 140:
#         print("Từ chối do huyết áp")

#     elif blood_sugar >= 150:
#         print("Từ chối do đường huyết")

#     else:
#         print("ĐỦ ĐIỀU KIỆN")


# Ưu
# Thông báo rõ lý do.
# Phù hợp hệ thống y tế.


# Nhược
# Dài hơn.
# Chọn giải pháp

# Chọn Nested If vì:

# Dễ biết bệnh nhân bị từ chối do đâu.
# Dễ bảo trì và mở rộng.


# Python code

try:
    age = int(input("Nhập tuổi: "))
    blood_pressure = int(input("Nhập huyết áp: "))
    blood_sugar = int(input("Nhập đường huyết: "))

    if age < 0 or blood_pressure < 0 or blood_sugar < 0:
        print("Dữ liệu nhập vào không hợp lệ")

    else:
        if age >= 75:
            print("TỪ CHỐI PHẪU THUẬT - Tuổi quá cao")

        elif blood_pressure < 90 or blood_pressure > 140:
            print("TỪ CHỐI PHẪU THUẬT - Huyết áp không an toàn")

        elif blood_sugar >= 150:
            print("TỪ CHỐI PHẪU THUẬT - Đường huyết cao")

        else:
            print("ĐỦ ĐIỀU KIỆN PHẪU THUẬT")

except ValueError:
    print("Dữ liệu nhập vào không hợp lệ")