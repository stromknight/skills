# question-format-cleaner examples

## 示例1：自动提取目录并清洗

```bash
python3 scripts/question_cleaner.py \
  --input "/Users/stromknight.zhu/Downloads/人工智能概论_1774588448778.md" \
  --output-dir "处理结果_终极版"
```

## 示例2：指定章节目录文件

```bash
python3 scripts/question_cleaner.py \
  --input "/path/to/exam.md" \
  --chapter-file "/path/to/目录.txt" \
  --output-dir "处理结果"
```

## 示例3：要求解析必填

```bash
python3 scripts/question_cleaner.py \
  --input "/path/to/exam.md" \
  --require-solution
```
