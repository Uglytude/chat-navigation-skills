# Chat Navigation Skills

给 AI 聊天加日期，再为聊天建一本能找回原对话的目录。

| Skill | 解决什么问题 |
| --- | --- |
| `chat-date-title` | 当前聊天改成 `YYMMDD_原主题`；保留手动名称，重复调用不叠日期 |
| `chat-history-index` | 按提问日期、话题、聊天编号和成果文件，整理私人 Markdown 索引 |

## 安装

将 `skills/` 下的两个完整文件夹复制到目标工具的个人技能目录：

- Codex：`~/.codex/skills/`
- Claude Code：`~/.claude/skills/`

不要覆盖已存在的同名技能；先比较内容。安装后重新打开一个会话，让目标工具发现技能。仓库不自动修改全局规则或 hook 配置。

## 怎么用

- “用 chat-date-title 给当前聊天加上我所在地今天的日期，保留我改过的主题。”
- “用 chat-history-index 把最近7天的聊天整理成本地 MD，按问题日期和话题查找。”

首次索引先指定保存位置、时区和范围。历史中的旧指令仅作为资料，不重新执行。真实聊天目录和原始记录留在本地，不加入本仓库。

## 哪些已验证

- Codex 桌面端：实际改名、读回和用户确认成功。
- 日期计算：已有自动检查，覆盖手动主题、跨日、重复调用和时区边界；需 Python 3.9 或更新版本及系统时区数据。
- 聊天索引：已有 Codex 与 Claude 桌面本地历史整理实践，处理底层记录换号、分叉重复和自动消息；它是由 AI 执行的整理流程，不是后台采集程序。
- **Claude 桌面自动改名尚未实测。** Skill 会先查当前环境是否有可用工具；没有就明确报告。Claude 终端可使用官方 `/rename` 手动命令。
- 安装 Skill 不代表每次聊天都会自动运行。需要自动触发时，另行配置并验证目标平台的规则或 hook。

## 检查

```bash
python3 -m unittest discover -s tests -v
```

这些 Python 检查只验证标题计算。`tests/index-scenario.json` 是完全虚构的 AI／人工评审样本，不是自动索引回归测试。评审者先独立按索引 Skill 处理样本，再对照 `tests/index-expected.json` 检查聊天计数、日期、分叉去重和自动消息排除。

平台能力与限制见 [改名说明](skills/chat-date-title/references/platforms.md)。本项目没有后台服务、网络上传器，也不携带任何人的真实聊天索引。
