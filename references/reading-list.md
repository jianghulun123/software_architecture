# 阅读路径与资料来源

原则：学到哪章读哪几章，不提前囤书。每本书标注解决什么问题和何时读。

## 第一梯队：建立框架

- 《从零开始学架构》李运华。架构方法论主线：复杂度来源、架构设计流程、高性能与高可用与可扩展模式。中文友好，适合新手第一本。对应课程第 1、2、8 章前后读。
- *Head First Software Architecture*。概念入门，讲得浅显。英文吃力可跳过，用课程讲解代替。

## 第二梯队：专业词汇与边界

- *Fundamentals of Software Architecture*，Mark Richards 与 Neal Ford，第 2 版 2025 年。质量属性、模块化、耦合、架构风格、决策与风险。广度好，深度靠后面的书补。对应第 1、3、14 章。
- 《架构整洁之道》*Clean Architecture*，Robert C. Martin。依赖方向与边界。注意不要把书中目录结构当教条。对应第 3 章。

## 第三梯队：数据与分布式

- *Designing Data-Intensive Applications*，Martin Kleppmann，第 2 版 2026 年。存储、复制、分区、事务、流处理。选章精读。对应第 4、7、9、10 章。
- 《凤凰架构：构建可靠的大型分布式系统》周志明。中文分布式全景，偏 Java 生态，有五种架构风格的样例工程。对应第 9、10、14 章对照读。

## 第四梯队：生产环境与演进

- *Release It!* 第 2 版，Michael Nygard。稳定性反模式与模式：超时、熔断、舱壁、限流、背压。对应第 8、11 章。
- *Site Reliability Engineering*，Google SRE 团队。选读 SLO 与错误预算、监控、过载处理、事后复盘章节。对应第 11 章。
- *Software Architecture: The Hard Parts*，Ford 等。拆分单体、数据归属、一致性取舍的进阶读物。对应第 14、18 章。
- *Building Microservices* 第 2 版，Sam Newman。真要拆服务时再读，提前读容易过度设计。对应第 14 章。
- *Building Evolutionary Architectures*。架构适应度函数与演进治理。对应第 15、18 章。

## 工具书：查阅不通读

- *System Design Interview*，Alex Xu。练估算和典型系统题。面试框架不等于真实工程决策，注意区分。
- *A Philosophy of Software Design*，John Ousterhout。代码层设计，复杂度管理。
- *Learning Domain-Driven Design*，Vlad Khononov。业务复杂、边界难划时查。
- *Team Topologies*。团队结构与架构的相互影响。

## 在线资料

- AWS Well-Architected Framework，六大支柱当评审清单：https://aws.amazon.com/architecture/well-architected/
- Brendan Gregg 性能方法论，USE 方法出处：https://www.brendangregg.com/methodology.html
- C4 模型，架构图分层方法：https://c4model.com
- Martin Fowler 网站，MonolithFirst 与 Microservice Premium 等短文：https://martinfowler.com
- OWASP Top 10 与 ASVS，安全检查清单：https://owasp.org
- Azure Architecture Center，设计原则与云模式目录：https://learn.microsoft.com/azure/architecture/
- LLM 与 agent 生成代码的架构异味研究（2026），说明功能正确不等于可维护：https://arxiv.org/abs/2605.02741

## 使用说明

- 书中结论是作者在其约束下的取舍，不是定律。引用时同时写清适用条件。
- 版本与费率类信息变化快，用时查出版社与厂商最新页面，不凭记忆。
- 教程和二手转述按轶事处理。关键数字用官方文档、原著或自己的测量复核。
