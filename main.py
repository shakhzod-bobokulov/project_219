import numpy as np

def input_matrix(n):
    print(f"{n}x{n} matritsa elementlarini kiriting:")
    matrix = []

    for i in range(n):
        row = input(f"{i+1}-qator (masalan: 1 2 3): ").split()
        row = [float(x) for x in row]

        if len(row) != n:
            print("Xatolik: qator uzunligi noto'g'ri!")
            exit()

        matrix.append(row)

    return np.array(matrix)

print("Matritsa o'lchamini tanlang:")
print("1. 2x2")
print("2. 3x3")

choice = input("Tanlov: ")

if choice == "1":
    A = input_matrix(2)
elif choice == "2":
    A = input_matrix(3)
else:
    print("Noto'g'ri tanlov!")
    exit()

print("\nKiritilgan matritsa:")
print(A)

# --- Determinantni tekshirish ---
det = np.linalg.det(A)

print("\nDeterminant:", det)

if abs(det) < 1e-12:
    print("\n❌ Teskari matritsa mavjud emas! (determinant = 0)")
    exit()

# --- Teskari matritsa ---
inverse_A = np.linalg.inv(A)

print("\nTeskari matritsa (A⁻¹):")
print(inverse_A)
