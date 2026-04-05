# 这是一个示例 Python 脚本。

# 按 Shift+F10 执行或将其替换为您的代码。
# 按 双击 Shift 在所有地方搜索类、文件、工具窗口、操作和设置。


def print_hi(name):
    # 在下面的代码行中使用断点来调试脚本。
    print(f'Hi, {name}')  # 按 Ctrl+F8 切换断点。


# 按间距中的绿色按钮以运行脚本。
if __name__ == '__main__':
    print_hi('PyCharm')

# 访问 https://www.jetbrains.com/help/pycharm/ 获取 PyCharm 帮助

#导入工具包
import numpy as np
import pandas as pd
#import matplotlib.pyplot as plt
#import seaborn as sns
#from scipy import stats
#import warnings
#warnings.filterwarnings("ignore")

test_data=pd.read_csv("C:\\大学\\毕业论文\\阿里云天池大赛赛题解析\\02天猫重复购\\data_format1\\test_format1.csv",engine='python')#读取测试集数据
print(test_data.head(5))#查看测试数据集样例

user_log=pd.read_csv("C:\\大学\\毕业论文\\阿里云天池大赛赛题解析\\02天猫重复购\\data_format1\\user_log_format1.csv",engine='python')#读取用户行为日志集数据
print(user_log.head(5))#查看用户行为日志集数据集样例