# Gemma 4 的缓存共享

[上游说明](README.md) · [打开示例](standalone-gemma4.ipynb) · [学习路线](../../LEARNING_PATH.md)

## 中文导读

接着第 4 章的跨层共享实验，读[缓存版](standalone-gemma4-plus-kvcache.ipynb)。把每层读取的 K/V 来源标在一张表里。

## 动手检查

分别查看 [E2B](tests/test_e2b/gemma4_e2b_layer_debugger.py) 与 [E4B](tests/test_e4b/gemma4_e4b_layer_debugger.py) 的调试入口。先确认所用配置，再对照相同层的张量。

## 对照答案

同一份缓存被多层引用时，计算物理容量只计一次。窗口大小或头维度不同的层要分别计算。

阅读代码无需下载权重。运行前请先检查示例的数据、设备与依赖要求。
