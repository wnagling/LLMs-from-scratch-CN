# Qwen3.5 的两种状态

[上游说明](README.md) · [打开示例](qwen3.5.ipynb) · [学习路线](../../LEARNING_PATH.md)

## 中文导读

在 TransformerBlock 中追踪线性注意力和全注意力两条分支。结合[参考实现](qwen3_5_transformers.py)理解配置如何决定层类型。

## 动手检查

打开[缓存版](qwen3.5-plus-kv-cache.ipynb)，分别搜索 Qwen3_5LinearAttentionCache 与 KVCache。画两列，记录每一类状态的形状、更新与重置时机。

## 对照答案

线性注意力维护递归状态，全注意力保留历史键值。估计混合模型的存储量时需要分层求和。

阅读代码无需下载权重。运行前请先检查示例的数据、设备与依赖要求。
