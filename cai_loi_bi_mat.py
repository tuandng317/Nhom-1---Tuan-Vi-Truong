from db import database as db

db.reset_db()  # bắt đầu từ dữ liệu sạch

# Lỗi bí mật 1: Trạm T3 không còn ai thành thạo
db.execute("UPDATE ky_nang SET muc_thanh_thao = 1 WHERE ma_tram = 'T3'")

# Lỗi bí mật 2: SP-001 mất quy trình công đoạn thứ 4
db.execute("DELETE FROM quy_trinh WHERE ma_san_pham = 'SP-001' AND thu_tu = 4")

# Lỗi bí mật 3: SP-003 mất toàn bộ BOM
db.execute("DELETE FROM bom WHERE ma_san_pham = 'SP-003'")

print("Đã cài 3 lỗi bí mật vào database.")