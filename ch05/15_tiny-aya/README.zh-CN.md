# Tiny Aya 的输入与缓存

[上游说明](README.md) · [打开示例](standalone-tiny-aya.ipynb) · [学习路线](../../LEARNING_PATH.md)

## 中文导读

从 TinyAyaTokenizer 跟到 TinyAyaModel，定位 CohereLayerNorm 与 GroupedQueryAttention。观察归一化的维度以及查询和键值如何分头。

## 动手检查

在[缓存版](standalone-tiny-aya-plus-kv-cache.ipynb)中找 KVCache。给定同一批输入，写出预填充和单步追加时序列维的变化。

## 对照答案

更换语言后，相同字符数可能对应不同 token 数。比较缓存开销时使用实际 token 数，并固定批量与精度。

阅读代码无需下载权重。运行前请先检查示例的数据、设备与依赖要求。
