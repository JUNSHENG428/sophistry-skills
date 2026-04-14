# GitHub 提交指南

这份说明面向“已经在本地准备好项目文件，现在要把它发到自己的 GitHub”这一场景。

## 推荐做法

如果你熟悉命令行，优先用 Git 命令推送，而不是网页拖拽上传。原因很简单：

- 能保留提交历史
- 后续继续更新更方便
- CI、分支、Release 流程都更顺

## 第一步：在 GitHub 创建空仓库

在 GitHub 新建仓库时建议：

- Repository name：`sophistry-skills`
- Description：`中文诡辩识别、拆解与反制资料库，附带 CLI 检测工具`
- 选择 `Public` 或 `Private`
- 不要勾选自动生成 README、`.gitignore` 或 LICENSE

不要勾选这些初始化文件，是为了避免和本地已有内容冲突。

## 第二步：本地初始化并提交

在项目根目录执行：

```bash
git init
git branch -M main
git add .
git commit -m "Initial commit: add sophistry skills project"
```

如果已经初始化过仓库，就跳过 `git init`。

## 第三步：绑定远程仓库并推送

把下面的 `<your-github-username>` 替换成你的 GitHub 用户名：

```bash
git remote add origin https://github.com/<your-github-username>/sophistry-skills.git
git push -u origin main
```

如果你更习惯 SSH，也可以使用：

```bash
git remote add origin git@github.com:<your-github-username>/sophistry-skills.git
git push -u origin main
```

## 第四步：验证仓库内容

推送后检查这几件事：

- `README.md` 是否正常渲染
- `docs/`、`examples/`、`cheatsheet/` 是否完整
- `.github/workflows/python-tests.yml` 是否被识别
- 仓库 Actions 页面里测试是否开始运行

## 建议补充的仓库设置

### Topics

可以添加这些话题标签：

- `logic`
- `critical-thinking`
- `debate`
- `education`
- `chinese`
- `cli`

### About

建议在仓库右侧 `About` 中补上：

- 一句简短描述
- 官网或文档链接（如果将来有）
- Topics

### Release

第一次发版可以从 `v1.1.0` 开始，说明本次相比原始资料包已经加入了：

- CLI 检测器增强
- Python 包结构
- pytest 测试
- GitHub Actions 自动测试
- README 与贡献文档重写

## 常见问题

### `remote origin already exists`

说明远程仓库已经配过。可以先查看：

```bash
git remote -v
```

如需替换：

```bash
git remote set-url origin https://github.com/<your-github-username>/sophistry-skills.git
```

### 推送时报认证错误

通常是以下原因之一：

- HTTPS 方式下没有可用的 GitHub Token
- SSH key 没有加到 GitHub
- 当前账号对目标仓库没有权限

### Actions 没跑起来

优先检查：

- 仓库是否成功推送了 `.github/workflows/python-tests.yml`
- 默认分支是不是 `main`
- 仓库设置里是否禁用了 Actions
