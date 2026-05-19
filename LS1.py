# Giải thích khái niệm “luồng thực thi từ trên xuống dưới” của cấu trúc if-elif-else.
# Nếu điều kiện 1 đúng sẽ thực hiện khối lệnh trong if và bỏ qua toàn bộ phần còn lại
# Nếu sai sẽ kiểm tra trong elif 
# Khi gặp điều kiện đúng đầu tiên sẽ thực thi khối lệnh đó rồi dừng
# Nếu sai tất cả thực hiện trong else

# Nguyên nhân khối lệnh RED bị bỏ qua là do đặt sai thứ tự thực hiện của điều kiện. 135 > 100 điều kiện này đúng nên sẽ chạy khối lệnh YELLOW và bỏ qua toàn bộ khối lệnh còn lại

print(" --- EMERGENCY TRIAGE SYSTEM --- ")
heart_rate = int(input("Enter patient's heart rate (bpm): "))

# Hệ thống phân loại ưu tiên
if heart_rate > 120:
    print("Priority: RED - Critical condition! Immediate action required.")
elif heart_rate > 100:
    print("Priority: YELLOW - Abnormal. Monitor closely.")
elif heart_rate < 60:
    print("Priority: BLUE - Bradycardia. Require ultrasound.")
else:
    print("Priority: GREEN - Stable. Please wait in the lobby.")

print("Triage process completed.")