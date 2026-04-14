# 诡辩技能包

> 一个面向中文语境的诡辩识别、拆解与反制资料库，附带可执行的命令行检测工具。

![Python](https://img.shields.io/badge/Python-3.10%2B-3776AB?logo=python&logoColor=white)
![License](https://img.shields.io/badge/License-MIT-yellow.svg)
![Docs](https://img.shields.io/badge/Content-Chinese%20Docs-0A7B83)

## 项目定位

这个项目不是“教人耍嘴皮子”的素材包，而是一个围绕中文争论场景整理的知识库：

- 系统梳理常见诡辩手法与破斥思路
- 提供职场、生活、谈判、网络论战等案例
- 附带一个可在终端中运行的 `sophistry_detector` 检测器
- 支持脚本集成、批量输入、JSON 输出和基础自动化测试

适用场景：

- 复盘争论、辩论、谈判中的论证质量
- 给内容审核、教育训练、沟通培训提供启发
- 快速定位“概念偷换 / 论题转移 / 人身攻击 / 滥用权威”等模式

> 免责声明：本项目仅用于逻辑分析、表达训练与批判性思维教育，不用于骚扰、操纵、欺骗或其他不当用途。

## 仓库结构

```text
sophistry-skills/
├── README.md
├── pyproject.toml
├── docs/                         # 方法论与体系化文档
├── examples/                     # 场景化案例与检测输入样例
├── cheatsheet/                   # 速查卡
├── sophistry_skills/             # Python 包
│   ├── cli.py
│   └── detector.py
├── tests/                        # pytest 测试
├── tools/
│   └── sophistry_detector.py     # 兼容旧用法的脚本入口
└── .github/workflows/
    └── python-tests.yml          # GitHub Actions 测试流程
```

## 快速开始

### 阅读内容

- [诡辩术概述](docs/01-诡辩术概述.md)
- [概念类诡辩](docs/02-概念类诡辩.md)
- [推理类诡辩](docs/04-推理类诡辩.md)
- [破斥诡辩方法](docs/06-破斥诡辩方法.md)
- [诡辩术速查卡](cheatsheet/诡辩术速查卡.md)

### 直接运行检测器

不安装也能用：

```bash
python3 tools/sophistry_detector.py "你懂什么？领导都发话了，大家都这么做。"
```

输出 JSON：

```bash
python3 tools/sophistry_detector.py --json --pretty "你行你上，不行别评价。"
```

批量分析文件，每行一条：

```bash
python3 tools/sophistry_detector.py --file examples/检测器输入示例.txt
```

列出当前支持的诡辩类型：

```bash
python3 tools/sophistry_detector.py --list-types
```

### 安装为可复用 CLI

推荐在虚拟环境中安装：

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -e '.[dev]'
```

安装后可直接运行：

```bash
sophistry-detector --json "为什么你不承认自己之前做错了？"
pytest
```

## 工具特性

当前检测器覆盖以下类别：

- 概念类：模糊概念、混淆概念、偷换概念、肆意曲解
- 判断类：含糊其词、回避表态、虚假隐含
- 推理类：错误三段论、自相矛盾、不明确表态
- 论题类：混淆论题、转移论题、偷换论题
- 推不出类：以人为据、滥用权威、人身攻击、诉诸感情
- 其他类：轻率概括、虚假预设、不当类比

每条命中结果会给出：

- 类别与诡辩类型
- 判断说明
- 触发线索
- 拆招重点
- 可直接复用的反问模板

## 示例

输入：

```text
你懂什么？领导都发话了，大家都这么做。
```

可识别出：

- `恶言泼语（人身攻击）`
- `假虎张威（滥用权威）`
- `众口铄金（以人为据）`

对应的拆招方向通常是：

- 不接人身攻击
- 把“谁说的”拉回“为什么对”
- 要求给出独立证据而不是人多势众

## 适合继续扩展的方向

- 引入更细的规则权重与误报控制
- 增加更多真实语料与对抗样本
- 加入 Web 界面或 API 服务层
- 补充更多中文网络话术、营销话术和面试话术案例

## 开发

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -e '.[dev]'
pytest
```

如果你只想本地快速验证而不安装，也可以直接：

```bash
python3 tools/sophistry_detector.py --json "你自己先做到再说。"
pytest
```

## 贡献

贡献说明见 [CONTRIBUTING.md](CONTRIBUTING.md)。

如果你准备把这个仓库发布到自己的 GitHub，可以先看 [GITHUB_SUBMIT_GUIDE.md](GITHUB_SUBMIT_GUIDE.md)。

## 许可证

本项目采用 [MIT](LICENSE) 许可证。
