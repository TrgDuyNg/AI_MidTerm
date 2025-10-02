import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from itertools import product

print("=== KIỂM TRA GIỮA KỲ - HỌC PHẦN: TRÍ TUỆ NHÂN TẠO ===")
print("Thời gian làm bài: 90 phút\n")

# ==============================================================================
# CÂU I (5đ): Cho hàm số f(x,y) = (x + 1)(x - 1)(x - 2) + y(y - 1)
# ==============================================================================

def f(x, y):
    """Hàm số f(x,y) = (x + 1)(x - 1)(x - 2) + y(y - 1)"""
    return (x + 1) * (x - 1) * (x - 2) + y * (y - 1)

# Tạo miền giá trị x, y ∈ (-5, -4.5, -4,..., 4, 4.5, 5)
x_values = np.arange(-5, 5.5, 0.5)
y_values = np.arange(-5, 5.5, 0.5)

print("CÂU I: Tìm điểm cực tiểu của hàm f(x,y) = (x + 1)(x - 1)(x - 2) + y(y - 1)")
print(f"Miền xác định: x, y ∈ {{{x_values[0]}, {x_values[1]}, ..., {x_values[-2]}, {x_values[-1]}}}")

# Tìm điểm cực tiểu
min_value = float('inf')
min_point = None

print("\nTính toán tất cả các điểm:")
for x in x_values:
    for y in y_values:
        value = f(x, y)
        if value < min_value:
            min_value = value
            min_point = (x, y)
        print(f"f({x:4.1f}, {y:4.1f}) = {value:8.3f}")

print(f"\n>>> ĐIỂM CỰC TIỂU: f({min_point[0]}, {min_point[1]}) = {min_value:.3f}")

# Vẽ đồ thị 3D
X, Y = np.meshgrid(x_values, y_values)
Z = f(X, Y)

fig = plt.figure(figsize=(12, 8))
ax = fig.add_subplot(111, projection='3d')

# Vẽ surface plot
surface = ax.plot_surface(X, Y, Z, cmap='viridis', alpha=0.8, edgecolor='none')

# Đánh dấu điểm cực tiểu
ax.scatter([min_point[0]], [min_point[1]], [min_value], 
          color='red', s=100, label=f'Cực tiểu: ({min_point[0]}, {min_point[1]}, {min_value:.3f})')

# Thiết lập nhãn và tiêu đề
ax.set_xlabel('x')
ax.set_ylabel('y')
ax.set_zlabel('f(x,y)')
ax.set_title('Đồ thị 3D của hàm f(x,y) = (x + 1)(x - 1)(x - 2) + y(y - 1)')
ax.legend()

# Thêm thanh màu
fig.colorbar(surface)

plt.tight_layout()
plt.show()

# ==============================================================================
# CÂU II (5đ): Cho hai vị từ Parent(x,y) và BloodBrother(x,y)
# ==============================================================================

print("\n" + "="*70)
print("CÂU II: Quan hệ gia đình với Parent(x,y) và BloodBrother(x,y)")

# Định nghĩa cơ sở dữ liệu quan hệ
parent_relations = [
    ("John", "Jack"),
    ("John", "Cathy"),
    ("Jack", "Jonas"),
    ("Cathy", "Jonas")
]

bloodbrother_relations = [
    ("Cathy", "Jonas")
]

print("\nCơ sở dữ liệu quan hệ:")
print("Parent(x,y) - x là bố mẹ của y:")
for p in parent_relations:
    print(f"  Parent({p[0]}, {p[1]})")

print("\nBloodBrother(x,y) - x và y là anh chị em ruột:")
for b in bloodbrother_relations:
    print(f"  BloodBrother({b[0]}, {b[1]})")

def parent(x, y):
    """Kiểm tra x có là bố mẹ của y không"""
    return (x, y) in parent_relations

def bloodbrother(x, y):
    """Kiểm tra x và y có là anh chị em ruột không (quan hệ đối xứng)"""
    return (x, y) in bloodbrother_relations or (y, x) in bloodbrother_relations

def relation():
    """Tìm tất cả các quan hệ"""
    all_people = set()
    for p in parent_relations:
        all_people.update(p)
    for b in bloodbrother_relations:
        all_people.update(b)
    return list(all_people)

# Thực hiện các câu hỏi logic
print("\n" + "="*50)
print("THỰC HIỆN CÁC PHÉP TOÁN LOGIC:")

people = relation()
print(f"\nTất cả mọi người trong cơ sở dữ liệu: {people}")

# 1. IF ∀x,y,z: Parent(x,y) ∧ Parent(x,z) ∧ BloodBrother(y,z) THEN Parent(x,z)
print("\n1. Kiểm tra luật: IF ∀x,y,z: Parent(x,y) ∧ Parent(x,z) ∧ BloodBrother(y,z) THEN Parent(x,z)")
rule1_violations = []
for x in people:
    for y in people:
        for z in people:
            if parent(x, y) and parent(x, z) and bloodbrother(y, z):
                if not parent(x, z):
                    rule1_violations.append((x, y, z))
                print(f"  Tìm thấy: Parent({x},{y}) ∧ Parent({x},{z}) ∧ BloodBrother({y},{z}) → Parent({x},{z})")

if not rule1_violations:
    print("  ✓ Luật 1 được thỏa mãn")
else:
    print(f"  ✗ Luật 1 bị vi phạm tại: {rule1_violations}")

# 2. IF ∀x,y,z: Parent(x,y) ∧ Parent(x,z) THEN BloodBrother(y,z)
print("\n2. Kiểm tra luật: IF ∀x,y,z: Parent(x,y) ∧ Parent(x,z) THEN BloodBrother(y,z)")
rule2_violations = []
for x in people:
    for y in people:
        for z in people:
            if y != z and parent(x, y) and parent(x, z):
                if not bloodbrother(y, z):
                    rule2_violations.append((x, y, z))
                print(f"  Tìm thấy: Parent({x},{y}) ∧ Parent({x},{z}) → BloodBrother({y},{z}): {bloodbrother(y, z)}")

if not rule2_violations:
    print("  ✓ Luật 2 được thỏa mãn")
else:
    print(f"  ✗ Luật 2 bị vi phạm tại: {rule2_violations}")

# 3. IF ∀x,y: BloodBrother(x,y) THEN BloodBrother(y,x)
print("\n3. Kiểm tra tính đối xứng: IF ∀x,y: BloodBrother(x,y) THEN BloodBrother(y,x)")
rule3_violations = []
for x in people:
    for y in people:
        if bloodbrother(x, y) and not bloodbrother(y, x):
            rule3_violations.append((x, y))

if not rule3_violations:
    print("  ✓ Tính đối xứng được thỏa mãn")
else:
    print(f"  ✗ Tính đối xứng bị vi phạm tại: {rule3_violations}")

# Câu hỏi về Jonas
print("\n" + "="*30)
print("PHÂN TÍCH VỀ JONAS:")
print(f"Jonas có bố mẹ là: {[p[0] for p in parent_relations if p[1] == 'Jonas']}")
print(f"Jonas có anh chị em ruột là: {[p for p in people if bloodbrother('Jonas', p) and p != 'Jonas']}")

# Suy luận bổ sung
print("\nSUY LUẬN BỔ SUNG:")
print("Từ cơ sở dữ liệu, ta có thể suy ra:")
print("- Jack và Cathy đều là con của John")
print("- Jonas là con của cả Jack và Cathy") 
print("- Cathy và Jonas là anh chị em ruột")
print("- Theo logic, Jack cũng nên là anh chị em ruột với Cathy (cùng bố mẹ)")

print("\n" + "="*70)
print("KẾT THÚC BÀI LÀM")