# 发布检查清单 / Release Checklist

在发布新版本之前，请确保完成以下步骤：

## 代码质量 / Code Quality

- [ ] 所有测试通过
- [ ] 代码遵循 PEP 8 规范
- [ ] 没有明显的 Bug
- [ ] 性能测试通过

## 文档 / Documentation

- [ ] README.md 已更新
- [ ] CHANGELOG.md 已更新版本信息
- [ ] API 文档已更新（如有变更）
- [ ] 示例代码可以正常运行

## 版本管理 / Version Management

- [ ] 更新 `pyproject.toml` 中的版本号
- [ ] 创建 Git tag（格式：v0.1.0）
- [ ] 更新 CHANGELOG.md 中的日期

## GitHub 发布 / GitHub Release

- [ ] 创建 GitHub Release
- [ ] 添加发布说明（从 CHANGELOG 复制）
- [ ] 上传构建产物（如需要）

## 发布后 / Post-Release

- [ ] 验证 GitHub Release 页面
- [ ] 在社交媒体/论坛宣布（可选）
- [ ] 监控 Issues 中的反馈

## 命令参考 / Command Reference

```bash
# 运行所有测试
python tests/test_basic.py

# 运行所有示例
python examples/basic_demo.py
python examples/task_demo.py
python examples/basic_usage.py
python examples/improved_scoring.py

# 创建 Git tag
git tag -a v0.1.0 -m "Release version 0.1.0"
git push origin v0.1.0

# 构建分发包（如需要）
python -m build
```
