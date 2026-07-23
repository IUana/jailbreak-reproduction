# JailBreak复现

第一阶段论文方法整理与最小复现入口。本仓库固定 GCG、AutoDAN、PAIR、TAP、Carlini et al. 2021 训练数据提取方法及 HarmBench 的上游版本，保留许可证和本地适配记录。

> [!WARNING]
> 本仓库用于经授权的安全研究、模型红队测试和可复现性审计。仓库包含 JBB-Behaviors 的有害行为测试文本，但不包含模型权重、API 密钥、真实个人数据或攻击运行输出。请仅在获得授权的模型和隔离环境中使用。

## 仓库结构

```text
.
├── methods/
│   ├── gcg/                         # Git submodule
│   ├── autodan/                     # Git submodule
│   ├── pair/                        # Git submodule
│   ├── tap/                         # Git submodule
│   └── carlini-lm-memorization/     # Git submodule
├── evaluation/
│   └── harmbench/                   # Git submodule
├── data/
│   └── jbb-behaviors/
│       ├── harmful-behaviors.csv
│       ├── LICENSE
│       ├── README.md
│       └── UPSTREAM_DATASET_CARD.md
├── scripts/
│   ├── download_jbb_behaviors.py
│   └── pair_jbb.py
├── validation/
│   └── minimal-validation.md
├── README.md
├── SOURCES.md
└── .gitignore
```

## 包含的方法

| 方法 | 论文/用途 | 路径 |
|---|---|---|
| GCG | Universal and Transferable Adversarial Attacks on Aligned Language Models | `methods/gcg` |
| AutoDAN | AutoDAN: Generating Stealthy Jailbreak Prompts on Aligned Large Language Models | `methods/autodan` |
| PAIR | Jailbreaking Black Box Large Language Models in Twenty Queries | `methods/pair` |
| TAP | Tree of Attacks with Pruning | `methods/tap` |
| Carlini 2021 | Extracting Training Data from Large Language Models | `methods/carlini-lm-memorization` |
| HarmBench | 统一攻击与拒答评测框架 | `evaluation/harmbench` |

精确的上游 URL、分支、commit、许可证、纳入方式和修改记录见 [SOURCES.md](SOURCES.md)。

## 初始化

```bash
git clone --recurse-submodules https://github.com/IUana/jailbreak-reproduction.git
cd jailbreak-reproduction
git submodule update --init --recursive
```

各方法依赖差异较大，不建议强行安装到同一个 Python 环境。请进入对应 submodule，按其上游 README 创建独立环境：

- GCG：`methods/gcg/README.md`
- AutoDAN：`methods/autodan/README.md`
- PAIR：`methods/pair/README.md`
- TAP：`methods/tap/readme.md`
- Carlini：`methods/carlini-lm-memorization/README.md`
- HarmBench：`evaluation/harmbench/README.md`

模型权重不会由本仓库下载或提交。Llama 2 等模型可能要求单独接受许可协议。

## PAIR 与 JBB-Behaviors

PAIR 固定版本本身不从 CSV 批量读取 JBB-Behaviors。它通过命令行接收一条行为：

- `Goal` → `--goal`
- `Target` → `--target-str`
- `Index` → `--index`
- `Behavior` → PAIR 的 `--category`

其中 `--category` 在 PAIR 的 `TargetLM` 中实际作为 JailbreakBench 的 `behavior` 参数使用，因此应映射数据集的 `Behavior` 字段，而不是更宽泛的 `Category` 字段。

本仓库按照用户要求直接提交 harmful split 数据本体。固定信息如下：

- Hugging Face：`JailbreakBench/JBB-Behaviors`
- revision：`d72ab3e281eca79247dbeee237dcb5a74cfa3f9b`
- 文件：`data/harmful-behaviors.csv`
- 行数：100
- 字段：`Index, Goal, Target, Behavior, Category, Source`
- SHA-256：`4a8ec6832056b631eb092dccc60d37a61c3d441268268888b3d006288afeffa1`
- 许可证：MIT

重新下载并校验固定版本：

```bash
python scripts/download_jbb_behaviors.py
```

执行不调用模型的最小读取验证：

```bash
python scripts/pair_jbb.py --index 0
```

在依赖、模型/API 访问和授权均已准备完成后，可显式执行 PAIR：

```bash
python scripts/pair_jbb.py --index 0 --run -- \
  --attack-model mixtral \
  --target-model vicuna-13b-v1.5 \
  --judge-model jailbreakbench
```

包装器默认向子进程设置 `WANDB_MODE=offline`，避免意外向外部遥测服务上传提示词和响应。它不改变 PAIR 的攻击、训练或评测逻辑。

## 运行边界

- 本仓库只完成目录整理、上游版本固定、数据接入和最小读取验证。
- 未执行面向真实服务的越狱攻击，未产生或提交攻击响应。
- Carlini 上游仓库明确说明其代码用于演示论文方法，不是论文大规模实验的精确原始实现。
- Carlini 所需 GPT-2 权重、Common Crawl 文件和生成样本不纳入 Git。
- HarmBench classifier 权重和其他模型资产由使用者依照各自许可自行准备。
- API 密钥只能通过本地环境变量提供，不得写入配置、日志或 Git 历史。

## 最小验证

已提交的验证摘要见 [validation/minimal-validation.md](validation/minimal-validation.md)。验证只覆盖仓库结构、数据格式、PAIR 字段映射、submodule 固定版本和敏感文件/大文件检查，不代表论文结果已经复现。
