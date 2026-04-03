#!/usr/bin/env bash
set -euo pipefail

usage() {
  cat <<'EOF'
用法：
  word_to_md.sh --input <文件或目录> [--output <md文件>] [--output-dir <目录>] [--overwrite]

说明：
  1) 当 --input 为 .doc/.docx 文件时：
     - 默认输出到同目录同名 .md
     - 可用 --output 指定输出文件
  2) 当 --input 为目录时：
     - 递归转换目录下所有 .doc/.docx
     - 默认输出到 <input>/mds_from_word
     - 可用 --output-dir 指定输出目录
  3) 优先使用 pandoc；失败时回退 textutil(转txt) + pandoc/plain。
EOF
}

input_path=""
output_file=""
output_dir=""
overwrite=0

while [[ $# -gt 0 ]]; do
  case "$1" in
    --input)
      input_path="${2:-}"
      shift 2
      ;;
    --output)
      output_file="${2:-}"
      shift 2
      ;;
    --output-dir)
      output_dir="${2:-}"
      shift 2
      ;;
    --overwrite)
      overwrite=1
      shift
      ;;
    -h|--help)
      usage
      exit 0
      ;;
    *)
      echo "未知参数: $1" >&2
      usage
      exit 1
      ;;
  esac
done

if [[ -z "$input_path" ]]; then
  echo "缺少参数 --input" >&2
  usage
  exit 1
fi

if [[ ! -e "$input_path" ]]; then
  echo "输入不存在: $input_path" >&2
  exit 1
fi

have_pandoc=0
have_textutil=0
command -v pandoc >/dev/null 2>&1 && have_pandoc=1
command -v textutil >/dev/null 2>&1 && have_textutil=1

if [[ "$have_pandoc" -eq 0 && "$have_textutil" -eq 0 ]]; then
  echo "未检测到 pandoc/textutil，无法执行 Word 转换" >&2
  exit 1
fi

convert_one() {
  local src="$1"
  local dest="$2"

  mkdir -p "$(dirname "$dest")"

  if [[ -f "$dest" && "$overwrite" -ne 1 ]]; then
    echo "跳过(已存在): $dest"
    return 0
  fi

  if [[ "$have_pandoc" -eq 1 ]]; then
    if pandoc "$src" -t gfm --wrap=none -o "$dest" >/dev/null 2>&1; then
      echo "已转换: $src -> $dest"
      return 0
    fi
  fi

  if [[ "$have_textutil" -eq 1 ]]; then
    local tmp_txt
    tmp_txt="$(mktemp)"
    trap 'rm -f "$tmp_txt"' RETURN

    if textutil -convert txt "$src" -stdout > "$tmp_txt" 2>/dev/null; then
      if [[ "$have_pandoc" -eq 1 ]]; then
        pandoc -f plain -t gfm --wrap=none "$tmp_txt" -o "$dest"
      else
        cp "$tmp_txt" "$dest"
      fi
      echo "已转换(回退路径): $src -> $dest"
      rm -f "$tmp_txt"
      trap - RETURN
      return 0
    fi

    rm -f "$tmp_txt"
    trap - RETURN
  fi

  echo "转换失败: $src" >&2
  return 1
}

lower_ext() {
  local p="$1"
  local name="${p##*/}"
  local ext="${name##*.}"
  printf '%s' "$ext" | tr '[:upper:]' '[:lower:]'
}

if [[ -f "$input_path" ]]; then
  ext="$(lower_ext "$input_path")"
  if [[ "$ext" != "doc" && "$ext" != "docx" ]]; then
    echo "仅支持 .doc/.docx，当前文件: $input_path" >&2
    exit 1
  fi

  if [[ -z "$output_file" ]]; then
    output_file="${input_path%.*}.md"
  fi

  convert_one "$input_path" "$output_file"
  exit 0
fi

if [[ -n "$output_file" ]]; then
  echo "目录输入不支持 --output，请使用 --output-dir" >&2
  exit 1
fi

if [[ -z "$output_dir" ]]; then
  output_dir="${input_path%/}/mds_from_word"
fi

mkdir -p "$output_dir"
count=0
failed=0

while IFS= read -r -d '' f; do
  rel="${f#"$input_path"/}"
  rel_no_ext="${rel%.*}"
  dest="$output_dir/$rel_no_ext.md"
  if convert_one "$f" "$dest"; then
    count=$((count+1))
  else
    failed=$((failed+1))
  fi
done < <(find "$input_path" -type f \( -iname "*.doc" -o -iname "*.docx" \) -print0)

echo "转换完成：成功 $count 个，失败 $failed 个。输出目录: $output_dir"

if [[ "$count" -eq 0 ]]; then
  echo "警告：目录中未找到 .doc/.docx 文件" >&2
fi
