# Dữ liệu thống kê gốc của bạn
data = [
    ("Faker", "10", "2", "8"),      
    ("ShowMaker", "15", "0", "10"), 
    ("Chovy", "12", "ba", "5")      
]

def tinh_toan(ds):
    print("--- BẢNG XẾP HẠNG KDA ---")
    for x in ds:
        n = x[0]
        k = x[1]
        d = x[2]
        a = x[3]
        
        try:
            kda = (int(k) + int(a)) / int(d)
            print("Tuyển thủ", n, "có chỉ số KDA là:", kda)
            
        except ZeroDivisionError:
            print(f"{n}: KDA Hoàn hảo (Perfect Game)!")
            
        except ValueError:
            print(f"{n}: Lỗi dữ liệu không hợp lệ!")


# Khi Python chạy lệnh trong block try, nếu gặp lỗi chia cho 0, 
# nó sẽ lập tức nhảy xuống block except ZeroDivisionError để 
# xử lý chứ không làm sập chương trình.
# Sau khi xử lý xong lỗi của người này, vòng lặp for vẫn tiếp tục chạy bình thường để tính điểm cho các tuyển thủ tiếp theo.

tinh_toan(data)