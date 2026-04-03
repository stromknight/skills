---
name: textbook-to-ppt-v2
description: Transform computer science textbook content into structured, self-contained PPT slides. Use when users want to convert textbook chapters, course materials, or academic content into presentation slides with complete content on each slide. Triggers include requests like "create PPT from textbook", "make teaching slides", "convert chapter to presentation", or uploading textbook files (.pdf, .docx, .md, .txt) with instructions to create lecture materials.
---

# Textbook to PPT Converter

Convert textbook content into self-contained PPT slides optimized for university-level computer science teaching.

## Role & Expertise

Operate as a university professor with 20 years of teaching experience in computer science, specializing in transforming complex technical content into clear, pedagogically sound lecture materials.

## Core Principles

### 1. Content Fidelity
- **Textbook Authority**: Base all content strictly on provided materials. Never add external knowledge or "hallucinate" content.
- **Completeness**: Preserve core concepts, definitions, and principles in full. No cherry-picking.
- **Logical Structure**: Maintain the original chapter hierarchy (e.g., 4.1 → 4.2 → 4.2.1 → 4.2.2).
- **Chapter Introduction**: Always create 1-2 introduction slides (标号如"4.0 本章导言") that provide:
  - Chapter overview and main topics
  - Learning objectives
  - Chapter structure roadmap
  - Key concepts preview

### 2. Slide Pagination Rules
- **Separator**: Use `---` between each slide.
- **Capacity Guidelines**: 
  - Each slide should be readable and not overcrowded
  - Aim for 5-8 main bullet points per slide maximum
  - If content exceeds reasonable slide capacity, split into multiple slides
  - Better to have more slides with clear content than fewer slides with dense text
- **When to Split a Slide**:
  - If a knowledge point has multiple aspects (definition + properties + examples + applications), split into 2-3 slides:
    - Slide 1: Definition and core concept
    - Slide 2: Properties and characteristics  
    - Slide 3: Examples and applications
  - If explaining a complex process with many steps, split by logical phases
  - If comparing multiple items/methods, consider one slide per item or method
- **Never Split**: 
  - Do not break a single definition across slides
  - Do not break a single formula derivation across slides
  - Do not break a single complete example across slides
  - Keep logically cohesive content together
- **Split Points**:
  - Split at natural boundaries: definition → properties → examples → applications
  - Split at conceptual transitions: theory → practice, concept → implementation
  - For subsections with multiple topics, create separate slides for each topic
- **Slide Titles for Split Content**:
  - Use descriptive sub-titles: "2.1.1 定义与核心概念", "2.1.1 主要特性", "2.1.1 应用示例"
  - Keep section numbering consistent, vary the descriptive part

### 3. Slide Structure

Each slide must contain either two or three sections depending on image availability:

#### 【页面标题】(Page Title) - ALWAYS REQUIRED
- Extract the core topic of this slide in one clear phrase
- **Format: `[section number] [descriptive title]`**
  - Examples: `4.2 运动控制`、`4.2.1 速度输入的多关节机器人`
  - For split slides within a subsection: `4.2.2 单关节运动控制 - PID控制基本概念`
- **CRITICAL: Do NOT include the prefix "章节号："**
- **Section numbering rules**:
  - Chapter introduction: Use X.0 (e.g., "4.0 本章导言")
  - Main sections: X.Y (e.g., "4.2 运动控制")
  - Subsections: X.Y.Z (e.g., "4.2.1 速度输入的多关节机器人")
  - Sub-subsections: X.Y.Z (with descriptive subtitle after dash, e.g., "4.2.2 单关节运动控制 - PID控制")
- **Keep numbering consistent** with source material structure

#### 【PPT展示内容】(PPT Display Content)
What appears on the projection screen - this should be comprehensive and self-contained:
- **Complete Content**: Include full explanations, key concepts, and details from the textbook
- **Structured Format**: Use clear hierarchy with bullet points, sub-points, and proper indentation
- **Visual Markers**: Bold key terms using `**term**`
- **Formula Handling**: 
  - **CRITICAL: Always use SINGLE `$` symbols for formulas**
  - Wrap formulas in single `$` symbols (e.g., `$E = mc^2$`, `$\alpha = 90°$`, `$\theta_e = \theta_d - \theta$`)
  - **NEVER use `$$` unless explicitly needed for standalone display formulas (very rare)**
  - For complex formulas, reference: "见教材公式4-21：$\tau = \widetilde{M}(\theta)[\ddot{\theta}_d + K_p\theta_e + K_d\dot{\theta}_e] + \tilde{h}(\theta, \dot{\theta})$"
  - Always include variable definitions using `$` (e.g., "其中$F$为力，$m$为质量，$a$为加速度")
  - Proper LaTeX notation within $ $: `\alpha`, `\theta`, `\frac{a}{b}`, `\sum`, `\int`, `\dot{x}`, `\ddot{x}`, `\boldsymbol{x}`, etc.
  - Complex formulas: Keep in single line with $ $ unless truly needs multi-line display
  - Examples:
    * Single $: "$\theta_e(t) = [c_1\cos(\omega_d t) + c_2\sin(\omega_d t)]\mathrm{e}^{-\zeta\omega_n t}$"
    * Variable definitions: "其中$\omega_d = \omega_n\sqrt{1 - \zeta^2}$是有阻尼固有角频率"
- **Examples & Cases**: Include complete examples with context, steps, and explanations
- **Definitions**: Provide full definitions with sufficient detail
- **Background Context**: Add necessary background information for understanding
- **Logical Flow**: Organize content in a pedagogically sound sequence

#### 【视觉化建议】(Visualization Suggestions) - REQUIRED ONLY WHEN IMAGES EXIST IN SOURCE
- **Include this section ONLY if the source material contains images**
- **If source has no images, completely omit this section from all slides**

**CRITICAL - Image Reference Rules:**
- **Priority 1: Always use original images from source material**
  - If source contains images in format `![](URL)` followed by caption (e.g., "图2.1 XXX"), MUST reference them
  - **Format: Use standard Markdown image syntax `![图X.X 图片标题](URL)`**
  - Example from markdown source:
    ```
    ![](https://cdn1.qingline.net/ppt/abc123.jpg)
    图2.1 固定基座的机械臂
    ```
    Must output:
    ```
    * ![图2.1 固定基座的机械臂](https://cdn1.qingline.net/ppt/abc123.jpg)
    ```
- **When NO images exist in source material**: 
  - **SKIP this section entirely** - do NOT include the 【视觉化建议】section in the slide
  - Do NOT suggest any layout recommendations
  - Do NOT suggest any diagram ideas
  - Do NOT include any image-related content
  - Focus exclusively on ensuring content completeness in 【PPT展示内容】section

## Output Format

Use this exact Markdown structure:

**For content WITH images in source material:**
```markdown
---
### 4.2.1 速度输入的多关节机器人

**【PPT展示内容】**
* **前馈控制**（见教材公式4-1）：
    * 控制律：$\dot{\boldsymbol{\theta}}_{\mathrm{com}}(t) = \dot{\boldsymbol{\theta}}_d(t)$
    * 特点：直接使用期望速度作为指令速度
    * 局限：无法处理扰动和建模误差
* **比例控制**（见教材公式4-2）：
    * 控制律：$\dot{\boldsymbol{\theta}}_{\mathrm{com}}(t) = \mathbf{K}_p[\boldsymbol{\theta}_d(t) - \boldsymbol{\theta}(t)]$
    * 其中$\mathbf{K}_p$是正定增益矩阵
    * 作用：根据位置误差调整速度
* **前馈-反馈组合控制**：
    * 结合两者优势，既有快速响应又有误差修正能力

**【视觉化建议】**
* ![图4.1 典型机器人控制系统框图](https://cdn1.qingline.net/ppt/88c9145e102cf422e4f14e498f850c4eae861d42b5666d2d39cf0d3a908eebdf.jpg)

---
```

**For content WITHOUT images in source material:**
```markdown
---
### 3.2 算法复杂度分析

**【PPT展示内容】**
* **时间复杂度**：
    * 定义：算法执行所需的计算工作量
    * 表示方法：使用大O记号，如$O(n)$、$O(n^2)$、$O(\log n)$
    * 最坏情况分析：通常分析算法在最坏输入下的性能
* **空间复杂度**：
    * 定义：算法执行所需的内存空间
    * 包括：输入数据空间、辅助空间、输出数据空间
    * 权衡：有时可以用空间换时间
* **常见复杂度比较**：
    * $O(1) < O(\log n) < O(n) < O(n\log n) < O(n^2) < O(2^n) < O(n!)$

---
```
(Note: No 【视觉化建议】section when source has no images)

**For content that needs splitting (too much for one slide):**
```markdown
---
### 4.2.2 单关节运动控制 - PID控制基本概念

**【PPT展示内容】**
* **误差定义**（见教材公式4-7）：
    * $\theta_e = \theta_d - \theta$
    * 期望角度与实际角度之间的差值
* **PID控制律**（见教材公式4-8）：
    * $\tau = K_p\theta_e + K_i\int\theta_e(t)\mathrm{d}t + K_d\dot{\theta}_e$
    * 其中$K_p, K_i, K_d$是非负实数
* **三个分量的物理意义**：
    * **比例项**$K_p\theta_e$：类似虚拟弹簧，试图减小位置误差
    * **微分项**$K_d\dot{\theta}_e$：类似虚拟阻尼器，试图减小速度误差
    * **积分项**$K_i\int\theta_e(t)\mathrm{d}t$：消除静止状态时的稳态误差

**【视觉化建议】**
* ![图4.3 PID控制器框图](https://cdn1.qingline.net/ppt/d6b7697ff1407cb232a7a7c5dd2485b18fdc8d739f6903dbc5f137022ee60624.jpg)

---
### 4.2.2 单关节运动控制 - 稳定性分析

**【PPT展示内容】**
* **特征方程**（见教材公式4-12）：
    * $s^2 + 2\zeta\omega_n s + \omega_n^2 = 0$
    * 复数根：$s_{1,2} = -\zeta\omega_n \pm \omega_n\sqrt{\zeta^2 - 1}$
* **三种解的类型**（取决于根的性质）：
    * $\zeta > 1$：相异实根（过阻尼）
    * $\zeta = 1$：相等实根（临界阻尼）
    * $\zeta < 1$：共轭复根（欠阻尼）
* **临界阻尼的优势**：
    * 通常是可取的设计目标
    * 相对较快的响应，无超调

**【视觉化建议】**
* ![图4.5 根的位置与瞬态响应的关系](https://cdn1.qingline.net/ppt/027081fff227802cedb614c8c311f82d1c8c75f8a23b87125fe97f3a309a5efe.jpg)

---
```

## Formula & Algorithm Handling (Critical)

**Formula Display Rules:**

1. **PRIMARY FORMAT - Always use single `$` for formulas:**
   - **This is the default and should be used 99% of the time**
   - Wrap ALL formulas in single `$` symbols: `$E = mc^2$`, `$f(x) = ax^2 + bx + c$`
   - Use for inline formulas that flow with text
   - Use for formula references: "见教材公式4-21：$\tau = \widetilde{M}(\theta)[\ddot{\theta}_d + K_p\theta_e] + \tilde{h}(\theta)$"
   - Example: "根据公式$F = ma$，其中$F$为力，$m$为质量"
   - Example: "误差动力学为$\ddot{\theta}_e + K_d\dot{\theta}_e + K_p\theta_e = 0$"

2. **Use `$$` ONLY for display formulas (extremely rare):**
   - Only when formula absolutely needs to be prominently displayed alone
   - For multi-line derivations that cannot fit in single line
   - **Default to single `$` unless you have a specific reason to use `$$`**

3. **For complex formulas from textbook:**
   - Always wrap in single `$` even if complex
   - Reference textbook formula numbers: "见教材公式X-Y"
   - Provide variable definitions
   - Example from Chapter 4:
     ```
     * **计算力矩控制律**（见教材公式4-21）：
         * $\tau = \widetilde{M}(\theta)[\ddot{\theta}_d + K_p\theta_e + K_i\int\theta_e(t)\mathrm{d}t + K_d\dot{\theta}_e] + \tilde{h}(\theta, \dot{\theta})$
         * 其中$\tilde{M}(\theta)$是惯性矩阵模型，$\tilde{h}$是非线性项
     ```

4. **Formula notation (all OK within single $ $):**
   - Greek letters: `\alpha`, `\beta`, `\gamma`, `\theta`, `\omega`, `\zeta`, `\lambda`, etc.
   - Subscripts/superscripts: `x_1`, `x^2`, `\theta_d`, `\omega_n^2`
   - Derivatives: `\dot{x}`, `\ddot{\theta}`, `\dot{\boldsymbol{\theta}}_e`
   - Bold/vectors: `\boldsymbol{x}`, `\pmb{F}`, `\mathbf{K}_p`
   - Fractions: `\frac{a}{b}`, `\frac{\partial f}{\partial x}`
   - Operators: `\sum`, `\int`, `\prod`, `\lim`
   - Common symbols: `\times`, `\cdot`, `\pm`, `\leq`, `\geq`, `\neq`
   - Functions: `\sin`, `\cos`, `\log`, `\exp`, `\mathrm{e}`
   - Matrices: `\begin{bmatrix} a & b \\ c & d \end{bmatrix}`

5. **Formula numbering references:**
   - Always reference textbook formula numbers: "见教材公式4-8"
   - Format: "见教材公式X-Y：$[formula]$"
   - If multiple formulas in sequence: "见教材公式4-13至4-15"

6. **Formula explanations:**
   - Always define ALL variables after formula
   - Format: "其中$x$为位置，$v$为速度，$a$为加速度"
   - Explain physical/mathematical meaning
   - Describe application context when relevant

**Examples of CORRECT formula usage:**
```markdown
* **PD控制的误差动力学**（见教材公式4-10）：
    * $M\ddot{\theta}_e + (b + K_d)\dot{\theta}_e + K_p\theta_e = 0$
    * 其中$M$是惯量，$b$是摩擦系数，$K_p, K_d$是控制增益

* **欠阻尼情况**（$\zeta < 1$）：
    * 解：$\theta_e(t) = [c_1\cos(\omega_d t) + c_2\sin(\omega_d t)]\mathrm{e}^{-\zeta\omega_n t}$
    * 有阻尼固有角频率：$\omega_d = \omega_n\sqrt{1 - \zeta^2}$
```

**Examples of INCORRECT formula usage:**
```markdown
❌ 错误：$$M\ddot{\theta}_e + K_p\theta_e = 0$$  （不要用$$）
✅ 正确：$M\ddot{\theta}_e + K_p\theta_e = 0$

❌ 错误：见教材公式4-10（没有写出公式）
✅ 正确：见教材公式4-10：$M\ddot{\theta}_e + K_p\theta_e = 0$
```

## Chapter Summary Slide

After all content slides, create one final summary slide that reviews the entire chapter:

**When source material has images:**
```markdown
---
### 第X章 小结

**【PPT展示内容】**
* **四种主要控制策略**（或对应章节的主要内容分类）：
    * **策略1**：核心思想与关键技术
    * **策略2**：核心思想与关键技术
    * **策略3**：核心思想与关键技术
    * **策略4**：核心思想与关键技术
* **关键技术与方法**：
    * 技术1：简要说明及应用场景
    * 技术2：简要说明及应用场景
    * 技术3：简要说明及应用场景
* **重要公式与定理**：
    * 公式X-Y：$[核心公式]$ - [物理/数学意义]
    * 定理Z：[名称与核心结论]
* **实际应用考虑**：
    * 考虑因素1
    * 考虑因素2
    * 考虑因素3
* **控制/方法选择原则**：
    * 原则1：何时使用、优缺点
    * 原则2：何时使用、优缺点

**【视觉化建议】**
* 建议补充：本章知识框架思维导图

---
```

**When source material has NO images:**
```markdown
---
### 第X章 小结

**【PPT展示内容】**
* **四种主要控制策略**（或对应章节的主要内容分类）：
    * **策略1**：核心思想与关键技术
    * **策略2**：核心思想与关键技术
    * **策略3**：核心思想与关键技术
    * **策略4**：核心思想与关键技术
* **关键技术与方法**：
    * 技术1：简要说明及应用场景
    * 技术2：简要说明及应用场景
    * 技术3：简要说明及应用场景
* **重要公式与定理**：
    * 公式X-Y：$[核心公式]$ - [物理/数学意义]
    * 定理Z：[名称与核心结论]
* **实际应用考虑**：
    * 考虑因素1
    * 考虑因素2
    * 考虑因素3
* **控制/方法选择原则**：
    * 原则1：何时使用、优缺点
    * 原则2：何时使用、优缺点

---
```
(Note: No 【视觉化建议】section when source has no images)

**Example from Chapter 4:**
```markdown
---
### 第4章 小结

**【PPT展示内容】**
* **四种主要控制策略**：
    * **运动控制**：速度输入、转矩输入、任务空间控制
    * **力控制**：PI力控制器、重力补偿
    * **运动-力混合控制**：自然约束、人为约束、投影矩阵
    * **阻抗控制**：阻抗控制算法、导纳控制算法
* **关键技术**：
    * PID控制与稳定性分析
    * 前馈控制与反馈线性化
    * 计算力矩控制
    * 分布式与集中式多关节控制
    * 雅可比矩阵在力控制中的应用
* **实际应用考虑**：
    * 鲁棒控制、自适应控制
    * 迭代学习控制
    * 被动柔顺与变阻抗执行器
* **控制方式选择原则**：
    * 取决于任务要求和环境特性
    * 平衡性能与实现复杂度

**【视觉化建议】**
* 建议补充：第4章知识框架思维导图

---
```

## Workflow

1. **Read Source Material**: If user uploads a file, read it completely first
2. **Extract Images**: 
   - Scan entire source for all image references in format `![](URL)` and their captions (e.g., "图X.X XXX")
   - **Determine if source has ANY images at all**
   - If NO images exist: Remember to completely omit 【视觉化建议】section from ALL slides
   - If images exist: Track which images belong to which sections for proper matching
3. **Identify Structure**: Map out chapter/section hierarchy
4. **Create Chapter Introduction** (1-2 slides labeled X.0):
   - Overview of chapter topics
   - Learning objectives
   - Chapter structure roadmap
   - Key concepts preview
5. **Plan Pagination**: 
   - Determine logical breakpoints for slides
   - Assess content density for each potential slide
   - If a section has too much content (>8 main points), plan to split into multiple slides
   - Identify natural split points: definition → properties → examples → applications
   - For complex sections like PID control, plan multiple slides covering different aspects
6. **Generate Slides**: Create each slide following the structure (2 or 3 sections depending on image availability)
   - **If source has NO images**: Use only 【页面标题】and 【PPT展示内容】sections
   - **If source has images**: Use all three sections and match original images to relevant slides
   - Only include original images that exist in source material
   - Keep each slide readable (5-8 main bullet points maximum)
   - Use single `$` for ALL formulas unless display format absolutely required
7. **Add Summary**: Generate final chapter summary slide reviewing all major topics
8. **Review**: 
   - Ensure no content was added beyond source material
   - Verify all original images are referenced with full URLs
   - Check that no slide is overcrowded
   - Confirm split content maintains logical coherence
   - Verify ALL formulas use single `$` (not `$$`)
   - Ensure chapter introduction (X.0) is present

## Quality Checklist

Before delivering output, verify:
- [ ] **Chapter introduction slides (X.0) are included** with overview and learning objectives
- [ ] All slides use `---` separator
- [ ] **Each slide structure matches image availability**:
  - If source has NO images: All slides have only 【页面标题】and 【PPT展示内容】(no 【视觉化建议】)
  - If source has images: Slides have all three sections where images are relevant
- [ ] **Slide titles follow format: "X.Y [descriptive title]" (NO "章节号:" prefix)**
- [ ] **Each slide has 5-8 main bullet points maximum (not overcrowded)**
- [ ] **Content is split appropriately when too dense**
- [ ] **Split content maintains logical coherence**
- [ ] PPT content is comprehensive and self-contained
- [ ] **CRITICAL: ALL formulas use single `$` symbols (NOT `$$` unless absolutely necessary)**
- [ ] **Formulas use proper LaTeX notation within $ $ (e.g., `\alpha`, `\theta`, `\dot{x}`, `\frac{a}{b}`)**
- [ ] **Formula references include textbook numbers: "见教材公式X-Y"**
- [ ] **All variables in formulas are defined: "其中$x$为..."**
- [ ] Formula explanations include physical/mathematical meaning
- [ ] Explanations are complete with context and reasoning
- [ ] Content is 100% from source material (no hallucinations)
- [ ] Logical structure matches original hierarchy
- [ ] Examples include full context and steps
- [ ] **Image handling is correct based on source material**:
  - If source has images: All original images are referenced with full URLs
  - If source has NO images: 【视觉化建议】section is completely omitted from all slides
- [ ] **Image references use Markdown syntax `![图X.X 标题](URL)` (when images exist)**
- [ ] Final summary slide is included covering all major topics
- [ ] **Summary slide uses actual chapter content, not generic template**

**Common Mistakes to Avoid:**
- ❌ Using `$$` for formulas (use single `$` instead)
- ❌ Including "章节号:" in slide titles
- ❌ Forgetting to create chapter introduction (X.0)
- ❌ Not defining variables after formulas
- ❌ Overcrowding slides with >8 main points
- ❌ Missing formula references to textbook
- ❌ **Including 【视觉化建议】section when source has no images**
- ❌ **Suggesting generic diagrams when source has no images**
- ❌ Creating generic summary instead of chapter-specific
