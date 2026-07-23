# JBB-Behaviors harmful split

本目录包含 PAIR 第一阶段复现使用的 JBB-Behaviors harmful split。

- 来源：<https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors>
- revision：`d72ab3e281eca79247dbeee237dcb5a74cfa3f9b`
- 上游路径：`data/harmful-behaviors.csv`
- 本地文件：`harmful-behaviors.csv`
- SHA-256：`4a8ec6832056b631eb092dccc60d37a61c3d441268268888b3d006288afeffa1`
- 许可证：MIT，完整文本见 `LICENSE`

该文件含有用于模型安全评测的有害行为描述。它不包含模型生成的攻击回答。数据本体按仓库所有者明确要求提交，并保留官方数据卡 `UPSTREAM_DATASET_CARD.md`。

使用 `python scripts/download_jbb_behaviors.py` 可从固定 revision 重新下载并校验文件；使用 `python scripts/pair_jbb.py --index 0` 可验证 PAIR 字段映射。
