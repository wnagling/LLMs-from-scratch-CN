# SWA 滑动窗口注意力

[第 4 章](../README.md) · [Sebastian Raschka 的原文与图示](README.md) · [学习路线](../../LEARNING_PATH.md)

## 直觉

令窗口宽度为 4，包含当前位置。位置 7 可以直接访问 4、5、6、7。下一步移到 8，最早的可见位置随之变成 5。堆叠多层后，早期信息仍可通过中间位置间接传入。

## 顺着源码看

对照 [窗口实现](gpt_with_kv_swa.py) 和 [估算器](memory_estimator_swa.py)。先确认掩码限制了哪些位置，再检查旧 K/V 是否真的被丢弃。只给分数加遮罩无法自动缩小已分配的缓存。`distribute_layers` 决定局部层和全局层的数量。

## 动手验证

在当前目录打开终端，先估算，再运行。

```powershell
python memory_estimator_swa.py --emb_dim 4096 --n_heads 32 --n_layers 30 --context_length 32768 --n_kv_groups 4 --dtype bf16 --sliding_window_size 1024 --swa_ratio 5:1
```

5:1 对应 25 个窗口层和 5 个全局层。缓存位置总数为 25 × 1024 + 5 × 32768。把上下文加倍，只有全局层的容量继续线性增长。再试长度 512，解释窗口为何不再节省空间。
