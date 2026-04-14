# 贡献指南

欢迎改进这个项目的文档、案例和工具代码。优先欢迎三类贡献：

- 更准确的诡辩分类与反制说明
- 更贴近真实语境的中文案例
- 更稳的检测规则、测试样本和工程化改进

## 提交 Issue

适合提 Issue 的内容：

- 文档错误、重复、表述含混
- 检测器误报、漏报
- 新增案例、新增分类建议
- README、自动化、发布流程优化建议

建议描述清楚以下信息：

- 问题出现在什么文件或什么命令下
- 你的预期结果是什么
- 如果是检测器问题，最好附上最小复现文本

## 提交 Pull Request

### 基本流程

1. Fork 你的仓库副本，或直接在自己的分支上开发。
2. 克隆仓库：

```bash
git clone <your-repo-url>
cd sophistry-skills
```

3. 创建分支：

```bash
git checkout -b feature/improve-detector
```

4. 安装开发环境：

```bash
python3 -m venv .venv
source .venv/bin/activate
python3 -m pip install -e '.[dev]'
```

5. 修改并验证：

```bash
pytest
python3 tools/sophistry_detector.py --list-types
```

6. 提交并推送：

```bash
git add .
git commit -m "Improve detector rules and docs"
git push origin feature/improve-detector
```

7. 发起 Pull Request，并说明：

- 做了什么修改
- 为什么这样改
- 是否影响现有输出或分类逻辑

## 内容贡献规范

### 文档与案例

新增案例建议包含：

- 场景：发生在什么语境
- 话术：对方具体怎么说
- 分析：属于哪一类诡辩，为什么
- 应对：推荐的拆招方式与话术

推荐格式：

```markdown
## 案例标题

### 场景
简要交代背景

### 对方话术
> 具体原话

### 分析
**诡辩类型**：XX
**原因**：说明为什么命中该类诡辩

### 应对
**拆招重点**：说明策略
**示例回应**：
> 可以直接说的话
```

### 检测器规则

修改 `sophistry_skills/detector.py` 时，请尽量同时提供：

- 新增或修正的规则
- 至少一个正例
- 至少一个反例或误报风险说明
- 对应的测试更新

不要只堆叠宽泛正则而不解释误报成本。这个工具本质上是启发式规则，不是“命中即定论”。

## 代码规范

- Python 使用 4 空格缩进
- 优先保持标准库依赖，避免无必要第三方包
- 新逻辑尽量加测试
- 输出格式如有变化，请同步更新 README

## 审核标准

PR 合并前通常会看这几件事：

- 是否让内容更清晰，而不是更花哨
- 是否引入明显误报或分类混乱
- 是否破坏现有 CLI 用法
- 是否补充了必要的测试或文档说明

## 行为边界

- 不接受恶意操纵、骚扰、欺骗导向的内容补充
- 不接受人身攻击式示例说明
- 不接受未经说明的大规模复制粘贴外部材料

## 联系与维护

如有问题，请优先通过 Issue 或 Pull Request 讨论。
