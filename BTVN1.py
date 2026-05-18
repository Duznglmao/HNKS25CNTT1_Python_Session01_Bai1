"""
Chương trình không bị crash vì:
- Không có lỗi cú pháp
- Các biến đều được khai báo đúng
- Hàm print() vẫn nhận dữ liệu hợp lệ để in ra

Nguyên nhân gây lỗi logic:
Ở phần xuất phiếu khám bệnh, lập trình viên đã sử dụng sai biến.
Ví dụ:
print ('Tên bệnh nhân:', symptom);
-> In triệu chứng thay vì tên bệnh nhân
-> Dữ liệu bị hoán đổi sai vị trí nên kết quả hiển thị không đúng.
"""

print('--- HỆ THỐNG TIẾP NHẬN BỆNH NHÂN ---')
name_patient = input('Nhập tên bệnh nhân: ')
age = int(input('Mời bạn nhập tuổi: '))
symptom = input('Mời bạn nhập triệu chứng bệnh: ')

print('--- PHIẾU KHÁM BỆNH ---')
print('Tên bệnh nhân:', name_patient)
print('Tuổi:', age)
print('Triệu chứng:', symptom)