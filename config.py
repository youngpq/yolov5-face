# 检测配置
# 修改这里的参数，然后运行 python detect_face.py 即可

# 模型路径
# 可选: weights/yolov5n-0.5-face.pt, weights/yolov5n-face.pt,
#        weights/yolov5s-face.pt, weights/yolov5m-face.pt, weights/yolov5l-face.pt
WEIGHTS = 'weights/yolov5n-face.pt'

# 输入源
# '0' = 摄像头
# 'data/images/test.jpg' = 单张图片
# 'data/images/' = 整个文件夹
SOURCE = '0'

# 推理尺寸
IMG_SIZE = 640

# 是否显示结果窗口
VIEW_IMG = True

# 是否保存结果图片
SAVE_IMG = False
