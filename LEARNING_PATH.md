# 从 GPT 到推理系统

[目录](README.md) · [术语](GLOSSARY.md) · [实验记录](PROGRESS.md) · [上游差异](TRANSLATION_STATUS.md)

| 顺序 | 动手任务 | 可以继续的标志 |
|---|---|---|
| 1 | [附录 A](appendix-A) 与 [第 1 章](ch01)。用 PyTorch 实现一次矩阵乘法 | 能说出输出形状、dtype、设备和字节数 |
| 2 | [第 2 章](ch02)。用长度为 4 的窗口切 token | 能解释输入与标签为什么错开一位 |
| 3 | [第 3 章](ch03)。画出 4 × 4 因果掩码 | 改最后一个 token，前面位置的输出在 eval 下保持不变 |
| 4 | [第 4 章主体](ch04/01_main-chapter-code)。跑通 GPT | 能从 [B,T] 追到 [B,T,V]，解释生成时为何取最后一行 |
| 5 | [KV Cache 实验](ch04/03_kv-cache/README.zh-CN.md)。先算再测 | 核对三条路径的 logits，手算缓存字节数 |
| 6 | [架构扩展](ch04/README.md#推理与模型架构扩展)。先学 GQA、MLA、SWA，再选学其余主题 | 能分清改变头数、压缩表示、限制窗口和跨层共享 |
| 7 | [第 5 章](ch05)。训练小模型并加载权重 | 区分权重、梯度、优化器状态与推理缓存 |
| 8 | [第 6 章](ch06)、[第 7 章](ch07) 与 [附录 E](appendix-E) | 比较不同微调方式下的可训练参数量 |

## 第一次实验

在仓库根目录打开终端。已有可用的 PyTorch 时保留它，按需安装 tiktoken。全新 CPU 环境可运行以下命令。

```powershell
python -m venv .venv
.\.venv\Scripts\python.exe -m pip install torch tiktoken
.\.venv\Scripts\python.exe ch04/03_kv-cache/benchmark_cn.py --device cpu
```

已有环境可直接运行 `python ch04/03_kv-cache/benchmark_cn.py`。容量估算与绘图按需安装 numpy、matplotlib。测试需 pytest，SWA 测试还会导入[英文上游的 Python 包](https://github.com/rasbt/LLMs-from-scratch/tree/804498219166448c8b5ce7f83db8855a56ec91cb/pkg)。在各自目录单独运行 `python -m pytest -q 文件名.py -rs`，避免同名模块相互覆盖。部分上游测试首次运行需联网下载 GPT-2 分词数据。
