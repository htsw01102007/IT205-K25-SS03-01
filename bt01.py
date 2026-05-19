print("=== PHẦN MỀM TÍNH TỔNG QUỸ LƯƠNG ===")


total_budget = 0 


for i in range(1, 4):

    salary = int(input(f"Nhập lương nhân viên {i} (VNĐ): "))

    total_budget += salary 

print("-" * 35)
print(f"Tổng ngân sách quỹ lương = {total_budget:,} VNĐ")
print("====================================")