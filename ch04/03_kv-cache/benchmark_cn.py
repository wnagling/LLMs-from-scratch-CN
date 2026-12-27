"""离线对照实验。使用相同权重和固定输入，避免分词器下载和采样差异。"""
import argparse
import statistics
import time

import torch

from gpt_with_kv_cache import GPTModel
from gpt_with_kv_cache_optimized import GPTModel as PreallocatedGPT


@torch.inference_mode()
def run(device, prompt, steps, repeats):
    torch.manual_seed(42)
    cfg = dict(vocab_size=512, context_length=prompt + steps, emb_dim=128,
               n_heads=4, n_layers=3, drop_rate=0.0, qkv_bias=False,
               kv_window_size=prompt + steps)
    tokens = torch.randint(512, (1, prompt + steps), device=device)
    model = GPTModel(cfg).eval().to(device)
    preallocated = PreallocatedGPT(cfg).eval().to(device)
    preallocated.load_state_dict(model.state_dict())

    def sync():
        if device.type == "cuda":
            torch.cuda.synchronize(device)

    def forward(net, cached):
        net.reset_kv_cache()
        outputs = [net(tokens[:, :prompt], use_cache=cached)[:, -1].clone()]
        for i in range(prompt, prompt + steps):
            chunk = tokens[:, i:i+1] if cached else tokens[:, :i+1]
            outputs.append(net(chunk, use_cache=cached)[:, -1].clone())
        return torch.stack(outputs)

    ref = forward(model, False)
    for label, net, cached in [('full', model, False), ('cat', model, True),
                               ('prealloc', preallocated, True)]:
        out = forward(net, cached)
        torch.testing.assert_close(out, ref, atol=2e-5, rtol=1e-4)
        error = (ref - out).abs().max().item()
        times = []
        for _ in range(repeats):
            sync()
            start = time.perf_counter()
            forward(net, cached)
            sync()
            times.append(1000 * (time.perf_counter() - start))
        size = sum(t.numel() * t.element_size() for b in net.trf_blocks
                   for t in (b.att.cache_k, b.att.cache_v) if t is not None)
        print(f"{label:10} max_error={error:.3g} median_ms={statistics.median(times):.2f} kv_bytes={size}")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--device", choices=["cpu", "cuda"],
                        default="cuda" if torch.cuda.is_available() else "cpu")
    parser.add_argument("--prompt", type=int, default=128)
    parser.add_argument("--steps", type=int, default=32)
    parser.add_argument("--repeats", type=int, default=5)
    args = parser.parse_args()
    if min(args.prompt, args.steps, args.repeats) < 1:
        parser.error("prompt, steps and repeats must be positive")
    run(torch.device(args.device), args.prompt, args.steps, args.repeats)
