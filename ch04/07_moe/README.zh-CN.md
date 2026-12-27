# MoE 混合专家

[第 4 章](../README.md) · [Sebastian Raschka 的原文与图示](README.md) · [学习路线](../../LEARNING_PATH.md)

## 直觉

把一个前馈网络换成多个专家和一个路由器。路由器为每个 token 选出分数最高的 k 个专家，组合它们的输出。批量中的不同 token 可以选中不同专家，因此整批访问的专家数可能远大于 k。

## 顺着源码看

从 [普通前馈层](gpt_with_kv_ffn.py) 切换到 [专家实现](gpt_with_kv_moe.py)，跟踪打分、选取、分发和加权合并。再读 [参数估算器](memory_estimator_moe.py) 的 `estimate_params_and_hidden`。它针对单层前馈部分调整专家宽度，不能直接给出整机吞吐量。

## 动手验证

在当前目录打开终端，先估算，再运行。

```powershell
python memory_estimator_moe.py --emb_dim 7168 --hidden_dim 14336 --ffn_type swiglu --num_experts 8 --top_k 2 --match_dense
```

去掉 `--match_dense` 后保留每个专家的原始宽度。分别记录总参数和每个 token 激活的参数。8 选 2 只说明每个 token 经过两个专家，部署仍要考虑全部权重、路由不均和跨卡通信。
