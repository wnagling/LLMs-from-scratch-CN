# 用 Muon 和 AdamW 分组更新

[上游说明](README.md) · [打开示例](gpt_train_muon.py) · [学习路线](../../LEARNING_PATH.md)

## 中文导读

与[基线](gpt_train.py)对照。create_muon_optimizers 先收集 Embedding 参数名，再挑出非嵌入的二维参数交给 Muon，剩余参数交给 AdamW。

## 动手检查

列出一个线性层权重、一个偏置和一个嵌入矩阵的归属。跟踪训练循环的清梯度和更新操作，确保两组没有重复或遗漏。运行前检查 hasattr(torch.optim, 'Muon')。

## 对照答案

线性层的二维权重进入 Muon，偏置和嵌入进入 AdamW。即便嵌入也是二维矩阵，此处仍显式排除。缺少 Muon 的环境只能阅读或运行基线。

阅读代码无需下载权重。运行前请先检查示例的数据、设备与依赖要求。
