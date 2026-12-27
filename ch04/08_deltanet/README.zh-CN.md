# Gated DeltaNet 门控增量网络

[第 4 章](../README.md) · [Sebastian Raschka 的原文与图示](README.md) · [学习路线](../../LEARNING_PATH.md)

## 直觉

从一张记忆矩阵 S 开始。用当前键读取旧记忆，算出目标值与读出值的差，再按键的方向写回修正。遗忘门决定保留多少过去的信息，更新强度决定吸收多少新信息。普通注意力的输出门则直接缩放当前输出，两种门作用位置不同。

## 顺着源码看

[上游图解](README.md) 讨论了门控注意力与递归更新。这里提供的是[状态容量画图脚本](plot_memory_estimates_gated_deltanet.py)。比较 `calc_kv_bytes_total_mha` 与 `calc_kv_bytes_total_deltanet_no_conv` 的参数，后者不需要上下文长度。

## 动手验证

在当前目录打开终端，先估算，再运行。

```powershell
python plot_memory_estimates_gated_deltanet.py --emb_dim 2048 --n_heads 16 --n_layers 48 --dtype bf16
```

打开生成的 deltanet_memory_plot.pdf。MHA 逐位置存储，递归层保持固定形状的状态。短序列时固定状态也有成本。图中忽略了卷积状态，混合模型的全注意力层仍随上下文增长。本目录未提供完整 DeltaNet 模型。
