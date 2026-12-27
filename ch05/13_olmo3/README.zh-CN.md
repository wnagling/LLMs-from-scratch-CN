# OLMo 3 的逐层对照

[上游说明](README.md) · [打开示例](standalone-olmo3.ipynb) · [学习路线](../../LEARNING_PATH.md)

## 中文导读

从 OlmoTokenizer 开始，对照输入 ID、嵌入、注意力、归一化和残差路径，画出一个 TransformerBlock。

## 动手检查

读[逐层调试脚本](tests/olmo3_layer_debugger.py)，列出两份实现需要固定的权重、输入、精度和模式。然后对照[缓存版](standalone-olmo3-plus-kv-cache.ipynb)检查位置偏移。

## 对照答案

若第一层输入已经不同，先检查分词和嵌入。只有前缀对齐后，后续 logits 差异才能帮助定位缓存问题。

阅读代码无需下载权重。运行前请先检查示例的数据、设备与依赖要求。
