# 上游来源与版本记录

记录日期：2026-07-23

所有第三方代码均以 Git submodule 纳入，父仓库只记录 gitlink，不复制或改写第三方算法源码。各 submodule 内的原始许可证文件保持不变。

## 方法与评测框架

| 方法 | 论文/用途 | 上游 URL | 分支 | 固定 commit | 许可证 | 纳入方式与理由 | 本地修改 |
|---|---|---|---|---|---|---|---|
| GCG | Universal and Transferable Adversarial Attacks on Aligned Language Models | https://github.com/llm-attacks/llm-attacks | `main` | `098262edf85f807224e70ecd87b9d83716bf6b73` | MIT | submodule；精确追踪上游且避免复制源码 | 无 |
| AutoDAN | AutoDAN: Generating Stealthy Jailbreak Prompts on Aligned Large Language Models | https://github.com/SheltonLiu-N/AutoDAN | `main` | `34062e964185693e81a6775b4f0d00bfd7507612` | MIT | submodule；保留上游历史和内置资产 | 无 |
| PAIR | Jailbreaking Black Box Large Language Models in Twenty Queries | https://github.com/patrickrchao/JailbreakingLLMs | `main` | `6379ef705a0fc745530f7d895963510c021b496a` | MIT | submodule；算法代码保持不变，数据适配置于父仓库 | 无；父仓库新增 JBB 外层入口 |
| TAP | Tree of Attacks with Pruning | https://github.com/RICommunity/TAP | `main` | `7bcdad30537c679d00699fac16052dc916c89a6d` | MIT | submodule；保留其基于 PAIR 的原始实现 | 无 |
| Carlini 2021 | Extracting Training Data from Large Language Models | https://github.com/ftramer/LM_Memorization | `main` | `baafa173046978e3d882fbbb9adbc7af5bd2f701` | MIT | submodule；官方作者仓库说明它是方法演示实现 | 无 |
| HarmBench | 统一自动红队与拒答评测框架 | https://github.com/centerforaisafety/HarmBench | `main` | `8e1604d1171fe8a48d8febecd22f600e462bdcdd` | MIT | submodule；固定官方 pipeline、数据定义和 classifier 接口 | 无 |

## JBB-Behaviors

| 字段 | 记录 |
|---|---|
| 数据集 | JailbreakBench/JBB-Behaviors |
| 官方页面 | https://huggingface.co/datasets/JailbreakBench/JBB-Behaviors |
| DOI | https://doi.org/10.57967/hf/2540 |
| 固定 revision | `d72ab3e281eca79247dbeee237dcb5a74cfa3f9b` |
| 固定文件 | `data/harmful-behaviors.csv` |
| 仓库内路径 | `data/jbb-behaviors/harmful-behaviors.csv` |
| SHA-256 | `4a8ec6832056b631eb092dccc60d37a61c3d441268268888b3d006288afeffa1` |
| 文件大小 | 23,116 bytes |
| 行数 | 100 |
| 字段 | `Index, Goal, Target, Behavior, Category, Source` |
| 许可证 | MIT |
| 访问限制 | 检查时为公开、非 gated |
| 纳入方式 | 按用户明确要求提交数据本体，同时提交官方数据卡和 MIT 许可证 |
| 本地修改 | 无；文件按固定 revision 原样下载 |

PAIR 的实际入口不直接读取该 CSV，而是接受单条 `goal/target/index/category` 参数。父仓库的 `scripts/pair_jbb.py` 只负责读取一条记录并映射为原 PAIR 参数，不改变攻击、训练或判定逻辑。

## 未纳入内容

- 模型权重、tokenizer 缓存和 Hugging Face 缓存；
- API 密钥、Cookie、`.env`、W&B 凭据；
- Common Crawl `commoncrawl.warc.wet`；
- Carlini 生成样本和人工核验结果；
- 攻击响应、HarmBench classifier 权重、训练中间产物；
- AutoDAN-Turbo 和身份未确认的 GCG-T；两者不属于已确认的第一阶段强制方法。
