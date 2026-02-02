# tạo hàm đảo ngược chuỗi
def dao_nguoc(chuoi):
    return chuoi[::-1]
# Sử dụng hàm và in ra kết quả
input_string = input("Mời bạn nhập chuỗi cần đảo ngược: ")
print("Chuỗi sau khi đảo ngược là: ",dao_nguoc(input_string))