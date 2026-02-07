# 安全政策 / Security Policy

## 支持的版本 / Supported Versions

当前支持以下版本的安全更新：

| 版本 | 支持状态 |
| ------- | ------------------ |
| 0.1.x   | :white_check_mark: |

## 报告漏洞 / Reporting a Vulnerability

如果你发现了安全漏洞，请**不要**公开提交 Issue。

请通过以下方式私下报告：

1. 发送邮件至：yolaucn@gmail.com
2. 邮件主题：[SECURITY] 简要描述问题
3. 邮件内容应包括：
   - 漏洞的详细描述
   - 复现步骤
   - 潜在影响
   - 如果可能，提供修复建议

我们会在 48 小时内回复你的报告，并在确认漏洞后尽快发布修复版本。

---

## Reporting a Vulnerability

If you discover a security vulnerability, please **do not** create a public issue.

Please report it privately by:

1. Sending an email to: yolaucn@gmail.com
2. Subject: [SECURITY] Brief description
3. Include in your email:
   - Detailed description of the vulnerability
   - Steps to reproduce
   - Potential impact
   - Suggested fix (if possible)

We will respond to your report within 48 hours and release a fix as soon as possible after confirming the vulnerability.

## 安全最佳实践 / Security Best Practices

使用本项目时，请注意：

- 不要在代码中硬编码敏感信息（API 密钥、密码等）
- 使用环境变量管理配置
- 定期更新依赖包
- 在生产环境中使用最新的稳定版本

When using this project:

- Do not hardcode sensitive information (API keys, passwords, etc.)
- Use environment variables for configuration
- Keep dependencies up to date
- Use the latest stable version in production
