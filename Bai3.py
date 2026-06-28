#Phân tích:
# 1.1. Phân tích bài toán (I/O)
# Input
# name (chuỗi)
# bonus_atk (số)
# bonus_speed (số)
# Phép toán + giữa hai object sinh vật.

# Output
# Sinh vật mới sau khi lai tạo.
# Thông báo khi thi triển kỹ năng.
# Báo lỗi nếu:
# Khởi tạo trực tiếp Companion.
# Lai tạo sai loại sinh vật.
# 1.2. Đề xuất giải pháp
# Dùng ABC và @abstractmethod để tạo lớp trừu tượng Companion.
# Nạp chồng toán tử __add__() để hỗ trợ lai tạo bằng dấu +.
# Kiểm tra:
# type(self) == type(other)
# để chỉ cho phép lai tạo cùng loài.
# Lớp Dragon kế thừa Pet và Mount, dùng super() kết hợp **kwargs để khởi tạo đầy đủ cả bonus_atk và bonus_speed, tránh lỗi MRO.
# 1.3. Các bước thực hiện
# Bước 1: Import ABC, abstractmethod.
# Bước 2: Tạo lớp Companion, gồm:
# __init__()
# __add__()
# @abstractmethod unleash_skill()
# Bước 3: Xây dựng lớp Pet và Mount, kế thừa Companion, ghi đè unleash_skill().
# Bước 4: Xây dựng lớp Dragon(Pet, Mount), dùng super() và **kwargs, ghi đè unleash_skill().
# Bước 5: Viết chương trình test trong:
# if __name__ == "__main__":
# để kiểm tra tất cả các trường hợp.

#Phần code:
from abc import ABC, abstractmethod
class Companion(ABC):
    def __init__(self, name, level=1, **kwargs):
        self.name = name
        self.level = level
        super().__init__()
    def __add__(self, other):
        if type(self) != type(other):
            raise TypeError("Chỉ có thể lai tạo 2 sinh vật cùng loài!")
        new_name = f"{self.name} {other.name}"
        new_level = max(self.level, other.level) + 1
        if isinstance(self, Dragon):
            return Dragon(
                new_name,
                bonus_atk=self.bonus_atk + other.bonus_atk,
                bonus_speed=self.bonus_speed + other.bonus_speed,
                level=new_level,
            )
        elif isinstance(self, Pet):
            return Pet(
                new_name,
                bonus_atk=self.bonus_atk + other.bonus_atk,
                level=new_level,
            )
        elif isinstance(self, Mount):
            return Mount(
                new_name,
                bonus_speed=self.bonus_speed + other.bonus_speed,
                level=new_level,
            )
    @abstractmethod
    def unleash_skill(self):
        pass
class Pet(Companion):
    def __init__(self, name, bonus_atk, level=1, **kwargs):
        self.bonus_atk = bonus_atk
        super().__init__(name=name, level=level, **kwargs)

    def unleash_skill(self):
        print(f"{self.name} gầm gừ: Tấn công kẻ thù, gây {self.bonus_atk} sát thương!")


class Mount(Companion):
    def __init__(self, name, bonus_speed, level=1, **kwargs):
        self.bonus_speed = bonus_speed
        super().__init__(name=name, level=level, **kwargs)

    def unleash_skill(self):
        print(f"{self.name} hí vang: Tăng tốc độ di chuyển thêm {self.bonus_speed} điểm!")


class Dragon(Pet, Mount):
    def __init__(self, name, bonus_atk, bonus_speed, level=1):
        super().__init__(
            name=name,
            bonus_atk=bonus_atk,
            bonus_speed=bonus_speed,
            level=level
        )

    def unleash_skill(self):
        print(f"{self.name} thị uy:")
        Pet.unleash_skill(self)
        Mount.unleash_skill(self)


if __name__ == "__main__":

    print("===== Test Bẫy 1 =====")
    try:
        c = Companion("Test")
    except TypeError as e:
        print(e)

    print("\n===== Lai tạo =====")

    p1 = Pet("Sói Trắng", bonus_atk=50)
    p2 = Pet("Sói Đen", bonus_atk=60)

    p3 = p1 + p2

    print(
        f"{p3.name} | Cấp {p3.level} | Atk {p3.bonus_atk}"
    )

    print("\n===== Test Bẫy 2 =====")

    m1 = Mount("Ngựa", bonus_speed=10)

    try:
        p1 + m1
    except TypeError as e:
        print(e)

    try:
        p1 + 10
    except TypeError as e:
        print(e)

    print("\n===== Test Dragon =====")

    d1 = Dragon(
        "Rồng Lửa",
        bonus_atk=500,
        bonus_speed=200
    )

    print(
        f"{d1.name} | Atk {d1.bonus_atk} | Speed {d1.bonus_speed}"
    )

    print("\n===== Polymorphism =====")

    equipped = [p3, m1, d1]

    for obj in equipped:
        obj.unleash_skill()