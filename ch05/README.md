# 第五章：在无标签数据上进行预训练

## 本分支新增扩展导读

- [拆解训练吞吐量](10_llm-training-speed/README.zh-CN.md)
- [从普通 Qwen3 到缓存与专家模型](11_qwen3/README.zh-CN.md)
- [Gemma 3 的窗口与全局注意力](12_gemma3/README.zh-CN.md)
- [OLMo 3 的逐层对照](13_olmo3/README.zh-CN.md)
- [用两种模型重做第 5 章](14_ch05_with_other_llms/README.zh-CN.md)
- [Tiny Aya 的输入与缓存](15_tiny-aya/README.zh-CN.md)
- [Qwen3.5 的两种状态](16_qwen3.5/README.zh-CN.md)
- [Gemma 4 的缓存共享](17_gemma4/README.zh-CN.md)
- [用 Muon 和 AdamW 分组更新](18_muon/README.zh-CN.md)
- [相同种子为什么采出不同 token](19_cpu_mps_differences/README.zh-CN.md)

&nbsp;
## 章节主要代码

- [01_main-chapter-code](01_main-chapter-code) 包含了章节的主要代码。

&nbsp;
## 额外材料

- [02_alternative_weight_loading](02_alternative_weight_loading) 包含了从替代来源加载 GPT 模型权重的代码，以防 OpenAI 提供的模型权重不可用。
- [03_bonus_pretraining_on_gutenberg](03_bonus_pretraining_on_gutenberg) 包含了使用 Project Gutenberg 的全部书籍语料库上对大语言模型进行更长时间预训练的代码。
- [04_learning_rate_schedulers](04_learning_rate_schedulers) 包含了实现更复杂训练功能的代码，包括学习率调度器和梯度裁剪。
- [05_bonus_hparam_tuning](05_bonus_hparam_tuning) 包含了一个可选的超参数调优脚本。
- [06_user_interface](06_user_interface) 实现了一个交互式用户界面，用于与预训练的大语言模型进行互动。
- [07_gpt_to_llama](07_gpt_to_llama) 包含了将 GPT 架构实现转换为 Llama 3.2 的逐步指南，并加载来自 Meta AI 的预训练权重。
- [08_memory_efficient_weight_loading](08_memory_efficient_weight_loading) 包含了一个额外的笔记本，展示如何通过 PyTorch 的 `load_state_dict` 方法更高效地加载模型权重。
