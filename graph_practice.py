import matplotlib.pyplot as plt

# 데이터
x = [1, 2, 3, 4]
y = [1, 12, 7, 9]

# 그래프
plt.plot(x, y, marker='o')
plt.title("Graph")
plt.xlabel("X value")
plt.ylabel("Y value")

# 이미지 저장
plt.savefig("graph.png")

# 화면에도 표시 (선택)
plt.show()
