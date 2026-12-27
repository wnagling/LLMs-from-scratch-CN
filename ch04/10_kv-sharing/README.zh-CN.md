# KV Sharing 跨层共享

[第 4 章](../README.md) · [Sebastian Raschka 的原文与图示](README.md) · [学习路线](../../LEARNING_PATH.md)

## 直觉

让部分层生成 K/V，后续层复用它们，同时保留各层自己的查询。GQA 减少一层内的 KV 头数，跨层共享减少独立维护缓存的层数，两种方法可以组合。

## 顺着源码看

读 [共享版本](gpt_with_kv_sharing.py) 的 `shared_kv` 分支。输入为空时生成 K/V 并向外传递，已有共享值时直接读取。再对照 [独立版本](gpt_with_kv_mha.py)，观察新请求如何清空旧状态。共享改变了模型结构，不能假设任意预训练权重切换后输出一致。

## 动手验证

在当前目录打开终端，先估算，再运行。

```powershell
python memory_estimator_kv_sharing.py --context_length 8192 --emb_dim 2048 --n_heads 8 --n_layers 32 --n_kv_groups 4 --n_kv_producing_layers 16 --dtype bf16
```

假设各层长度和头维相同。32 层中只有 16 层保存独立缓存，再将 KV 头从 8 降到 4，总 K/V 负载相当于原始 MHA 的四分之一。把生产层数恢复到 32，隔离出 GQA 的贡献。
