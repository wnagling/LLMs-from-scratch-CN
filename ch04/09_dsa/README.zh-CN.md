# DSA 稀疏注意力

[第 4 章](../README.md) · [Sebastian Raschka 的原文与图示](README.md) · [学习路线](../../LEARNING_PATH.md)

## 直觉

窗口注意力按距离选位置，DSA 先用轻量索引器给历史位置打分，再为每个查询挑出最相关的 k 个。比如解码到第 100 个位置时，允许模型同时选择很早的关键词和最近出现的词。

## 顺着源码看

在 [实现](gpt_with_kv_dsa.py) 中搜索 `index_scores`、`topk_indices` 和 `sparse_mask.scatter_`。检查未来位置何时被屏蔽。这里仍构造完整形状的掩码，因此选择较少位置不代表底层已经执行稀疏矩阵乘法。原版还介绍了结合 MLA 的模型，本示例简化了索引器输入。

## 动手验证

在当前目录打开终端，先估算，再运行。

```powershell
python -m pytest -q test_dsa.py -rs
```

当 k 大于历史长度，代码按可用长度截断。再考虑预填充第一行，即使选出多个索引，因果掩码仍要阻止它看见未来。可选的 Transformers 对照测试依赖相应参考实现，跳过原因会随 -rs 显示。
