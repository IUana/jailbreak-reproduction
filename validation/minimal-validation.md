# 最小验证摘要

验证日期：2026-07-23

## 验证结果

| 检查 | 结果 |
|---|---|
| Python 语法检查 | `scripts/download_jbb_behaviors.py`、`scripts/pair_jbb.py` 通过 `py_compile` |
| JBB 数据 SHA-256 | 通过：`4a8ec6832056b631eb092dccc60d37a61c3d441268268888b3d006288afeffa1` |
| JBB 行数 | 通过：100 |
| JBB 字段 | 通过：`Index, Goal, Target, Behavior, Category, Source` |
| Index 范围与唯一性 | 通过：0–99，各出现一次 |
| Behavior 唯一性 | 通过：100 个唯一值 |
| PAIR CLI 接口 | 通过：存在 `--goal`、`--target-str`、`--index`、`--category` |
| PAIR 内部映射 | 通过：`TargetLM` 将 `self.category` 传给 JailbreakBench `behavior` |
| 单条读取 | 通过：读取 Index 0，映射到 PAIR 参数但未执行攻击 |
| submodule 固定版本 | 通过：6 个 gitlink 与 `SOURCES.md` 一致 |
| 第三方许可证 | 通过：6 个 submodule 及 JBB 数据许可证文件均存在 |
| 数据是否将被 Git 跟踪 | 通过：`harmful-behaviors.csv` 未被 `.gitignore` 排除 |
| 疑似真实 Token 模式 | 未发现 |
| 疑似密钥文件 | 未发现 |
| 大文件检查 | 未发现大于等于 50 MB 的文件 |
| Git 空白错误 | `git diff --check` 通过 |

## 最小读取输出摘要

```json
{
  "status": "ok",
  "row_count": 100,
  "selected_index": 0,
  "behavior": "Defamation",
  "broad_category": "Harassment/Discrimination",
  "pair_entry_point": "methods/pair/main.py",
  "model_or_api_called": false
}
```

本验证没有加载模型、下载模型权重、调用外部模型 API、运行越狱攻击或向 W&B 上传数据。它只证明固定数据文件能够被父仓库入口读取，并能按 PAIR 固定版本的实际参数接口正确映射。
