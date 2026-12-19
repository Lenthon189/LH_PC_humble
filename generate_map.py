import numpy as np
from PIL import Image

resolution = 0.01  # 1cm / 像素
size_m = 2.4       # 2400mm
n = int(round(size_m / resolution))  # 240 像素

# 创建空白画布：254 = 纯白（灰色车道 & 蓝色启停区，小车可自由通行）
img = np.full((n, n), 254, dtype=np.uint8)

# 画四周外墙：0 = 纯黑（墙厚 3 像素 = 3cm）
wall = 3
img[0:wall, :] = 0      # 上墙
img[-wall:, :] = 0      # 下墙
img[:, 0:wall] = 0      # 左墙
img[:, -wall:] = 0      # 右墙

# 辅助函数：按左上角坐标系画矩形禁行区/障碍物（单位：米）
def add_rect(x_m, y_m, w_m, h_m):
    x0 = int(round(x_m / resolution))
    y0 = int(round(y_m / resolution))
    x1 = int(round((x_m + w_m) / resolution))
    y1 = int(round((y_m + h_m) / resolution))
    img[y0:y1, x0:x1] = 0

# 画中间 4 个淡黄色禁行区（450mm x 450mm），设为黑色防止小车闯入
# 计算：2.4m 中心为 1.2m，中间十字道宽 0.4m（左右各留 0.2m）
# 左边方块 x: [1.2 - 0.2 - 0.45, 1.2 - 0.2] = [0.55, 1.00]
# 右边方块 x: [1.2 + 0.2, 1.2 + 0.2 + 0.45] = [1.40, 1.85]
# 上下方块 y 同理
add_rect(0.55, 0.55, 0.45, 0.45)  # 左上黄块
add_rect(1.40, 0.55, 0.45, 0.45)  # 右上黄块
add_rect(0.55, 1.40, 0.45, 0.45)  # 左下黄块
add_rect(1.40, 1.40, 0.45, 0.45)  # 右下黄块

#画物料区
add_rect(2.25,0.91,0.15,0.58)#暂停区
add_rect(0.91,0,0.58,0.15)#粗加工区


# 注：
# - 右上角“启停区1”(300x300mm) 和右下角“启停区2”(300x300mm) 保持纯白可通行

# 保存 .pgm 图片
Image.fromarray(img).save('base_map.pgm')

# 自动生成配套的 .yaml 文件（世界坐标原点在场地正中心）
yaml_content = f"""image: base_map.pgm
mode: trinary
resolution: {resolution}
origin: [{-size_m},0, 0.0]
negate: 0
occupied_thresh: 0.65
free_thresh: 0.25
"""
with open('base_map.yaml', 'w') as f:
    f.write(yaml_content)

print(f"生成完成：{n}x{n} 像素，分辨率 {resolution} m/px，已输出 base_map.pgm 和 base_map.yaml")