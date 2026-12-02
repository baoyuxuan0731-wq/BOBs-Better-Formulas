# BOBs-Better-Formulas

用 Codex 学习连续介质力学公式。每节课从公式的用途和物理过程开始，经过逐步推导和可复现的计算验证，最后用 Manim 表现变形、受力或运动。

## 开始学习

在这个仓库中打开 Codex，提供公式、教材章节或有权共享的公式截图。可以这样开始：

> 带我学习小应变张量公式。先定位它在变形运动学中的位置，然后停下来等我确认。

Codex 按[教学流程](AGENTS.md)推进。首课示例是[小应变张量](lessons/small-strain/README.md)，包含推导、算例、练习和动画分镜。

在仓库根目录运行符号检查：

```sh
python -m pip install sympy
python lessons/small-strain/verify.py
```

## 工具来源

| 工具 | 用途 |
| --- | --- |
| [Math Skills](https://github.com/panpanc/math-skills) | 概念解释、推导和练习 |
| [Scientific Agent Skills](https://github.com/K-Dense-AI/scientific-agent-skills) | 查阅 SymPy 技能和符号计算方法 |
| [Manim Skills](https://github.com/iart-ai/manim-skills) | 分镜和数学动画 |
| [Continuum Mechanics](https://github.com/nicoguaro/continuum_mechanics) | 可选的连续介质力学计算库 |

引入上游代码前遵循[第三方代码规则](AGENTS.md#第三方代码)，并更新[来源记录](THIRD_PARTY.md)。
