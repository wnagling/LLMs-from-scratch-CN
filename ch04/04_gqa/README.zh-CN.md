# GQA 分组查询注意力

[第 4 章](../README.md) · [Sebastian Raschka 的原文与图示](README.md) · [学习路线](../../LEARNING_PATH.md)

## 直觉

把 32 个查询头分成 4 组，每组 8 个查询头共用一对 K/V 头。每个查询头仍有自己的 Q，算出的注意力分布也可以不同。KV 头数等于查询头数时得到 MHA，降到 1 时得到 MQA。

## 顺着源码看

[分组实现](gpt_with_kv_gqa.py) 先把每步的 K/V 按序列维拼进缓存，直到计算注意力前才用 `repeat_interleave` 对齐查询头。对照 [MHA](gpt_with_kv_mha.py)，检查 `cache_k.shape` 和展开后的 `keys.shape`。展开会产生临时张量，常驻缓存缩小并不保证峰值显存同比下降。

## 动手验证

在当前目录打开终端，先估算，再运行。

```powershell
python memory_estimator_gqa.py --emb_dim 4096 --n_heads 32 --n_layers 32 --context_length 32768 --n_kv_groups 4 --batch_size 1 --dtype bf16
```

每头 128 维。按二进制单位，MHA 的 K/V 是 16 GiB，GQA 是 2 GiB。脚本若显示十进制 GB，请先换算。把组数改成 8，预测缓存变成 4 GiB。
