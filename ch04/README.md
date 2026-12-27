# 第四章：从零实现 GPT 模型以生成文本

## 推理与模型架构扩展

本分支新增中文讲解与练习，英文原文和示例代码保留在同一目录。首次学习请先完成本章主体，再从 KV Cache 开始。

- [KV Cache 键值缓存](03_kv-cache/README.zh-CN.md)
- [GQA 分组查询注意力](04_gqa/README.zh-CN.md)
- [MLA 多头潜在注意力](05_mla/README.zh-CN.md)
- [SWA 滑动窗口注意力](06_swa/README.zh-CN.md)
- [MoE 混合专家](07_moe/README.zh-CN.md)
- [Gated DeltaNet 门控增量网络](08_deltanet/README.zh-CN.md)
- [DSA 稀疏注意力](09_dsa/README.zh-CN.md)
- [KV Sharing 跨层共享](10_kv-sharing/README.zh-CN.md)

&nbsp;
## 章节主要代码

- [01_main-chapter-code](01_main-chapter-code) 包含了章节的主要代码。

&nbsp;
## 额外材料

- [02_performance-analysis](02_performance-analysis) 包含了可选代码，用于分析章节中实现的 GPT 模型的性能。

- [ch05/07_gpt_to_llama](../ch05/07_gpt_to_llama) 包含了将 GPT 架构实现转换为 Llama 3.2 的逐步指南，并从 Meta AI 加载预训练权重（完成第四章后可以查看不同的架构，但你也可以把它留到第五章后再看）。
