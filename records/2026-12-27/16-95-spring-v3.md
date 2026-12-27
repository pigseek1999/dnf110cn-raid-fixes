# 春节养成 V3 讨论记录

基于 30224d7、E988AE05 离线资源、服务端源码 b993564。更新[计划](../../docs/95-reverse-plan.md)、[V2 标注](../../docs/95-spring-v2.md)，新增[预算](../../docs/95-spring-v3.md)、[证据](../../docs/95-spring-audit-v3.md)及[离线试算](../../tools/spring_budget.py)。

核实世界图 19 和 20、票数、配方输入限制、三类打造配置、候选奖励的静态商城引用。运行 python tools/spring_budget.py，20,000 个样本均值 45.78 小时及 5,052 万金币，按目标打造有 2.73% 样本金币不足。未验证真实进图、动态商城、概率或经济。下一步讨论消耗和产出。仅文档与独立模拟，无需运行端回退。

提交检查使用 git diff --cached --check 和 python tools/check.py。
