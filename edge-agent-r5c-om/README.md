# NanoPi R5C 工业边缘自愈 Agent (MVP)
这是一个基于 OpenClaw 框架开发的工业级边缘节点运维 Agent，专为 NanoPi R5C 设计。

## 核心功能
- **硬件监测**：实时监控 2GB RAM 占用及 eMMC 存储物理寿命。
- **智能自愈**：集成 `opencode` 脚本，支持自动释放内存、清理冗余 Docker 容器。
