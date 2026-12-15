from db import database as db
from services import master_data as M

db.reset_db()  # bắt đầu từ dữ liệu sạch

db.execute("DELETE FROM ky_nang WHERE ma_tram = 'T4'")          # lỗi 1: T4 không có thợ
db.execute("DELETE FROM quy_trinh WHERE ma_san_pham = 'SP-003' AND thu_tu = 5")  # lỗi 2
db.execute("DELETE FROM bom WHERE ma_san_pham = 'SP-002'")      # lỗi 3: mất BOM

print(M.validate_master_data())

db.reset_db()  # trả lại dữ liệu sạch