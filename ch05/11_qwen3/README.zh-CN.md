# 从普通 Qwen3 到缓存与专家模型

[上游说明](README.md) · [打开示例](standalone-qwen3.ipynb) · [学习路线](../../LEARNING_PATH.md)

## 中文导读

先从 Qwen3Tokenizer 进入 Qwen3Model，沿着 TransformerBlock 找到 GroupedQueryAttention。记录查询头数与 KV 头数。

## 动手检查

把[带缓存版本](standalone-qwen3-plus-kvcache.ipynb)和[专家缓存版本](standalone-qwen3-moe-plus-kvcache.ipynb)分开读。第一轮只追 KVCache，第二轮再追 MoEFeedForward。

## 对照答案

缓存改变历史状态的复用方式。专家层改变前馈路径。只在同一模型、同一权重和输入下比较缓存开关。

阅读代码无需下载权重。运行前请先检查示例的数据、设备与依赖要求。
