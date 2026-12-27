# MLA 多头潜在注意力

[第 4 章](../README.md) · [Sebastian Raschka 的原文与图示](README.md) · [学习路线](../../LEARNING_PATH.md)

## 直觉

从一个位置的隐藏向量出发，先投影出较短的潜向量 C，再从 C 恢复不同头的 K 和 V。相比 GQA 在头之间共享 K/V，MLA 把历史信息压进每个位置的一份表示。

## 顺着源码看

在 [MultiHeadLatentAttention](gpt_with_kv_mla.py) 中依次搜索 `W_DKV`、`cache_c_kv`、`W_UK`、`W_UV`。先写出 C 的形状 [B,T,r]，再看恢复 K/V 时使用的历史长度。这份教学代码会重新展开历史，可能增加计算和临时显存。完整模型还可能保存独立的位置编码分量。

## 动手验证

在当前目录打开终端，先估算，再运行。

```powershell
python memory_estimator_mla.py --context_length 8192 --emb_dim 2048 --n_heads 16 --n_layers 48 --n_kv_groups 4 --latent_dim 512 --dtype bf16
```

忽略额外位置分量时，每层每位置 MHA 存 4096 个元素，GQA 存 1024 个，MLA 存 512 个。将 latent_dim 加倍，检验哪一列发生变化。估算器只能回答容量问题，无法说明压缩后的模型质量。
