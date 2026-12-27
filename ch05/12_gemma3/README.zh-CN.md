# Gemma 3 的窗口与全局注意力

[上游说明](README.md) · [打开示例](standalone-gemma3.ipynb) · [学习路线](../../LEARNING_PATH.md)

## 中文导读

从 Gemma3Model 定位 TransformerBlock。找出哪些层使用局部窗口，哪些层允许全局访问。用第 4 章的 SWA 公式估算容量。

## 动手检查

在[缓存版](standalone-gemma3-plus-kvcache.ipynb)查找 KVCache。用短于窗口和长于窗口两种长度画出可见范围。如果与参考输出不符，参考[逐层调试脚本](tests/gemma3_layer_debugger.py)。

## 对照答案

局部掩码控制可见性，缓存是否真的缩短取决于更新代码。逐层检查这两个条件。

阅读代码无需下载权重。运行前请先检查示例的数据、设备与依赖要求。
