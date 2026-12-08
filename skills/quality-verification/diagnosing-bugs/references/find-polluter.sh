#!/usr/bin/env bash
# ============================================================================
# GHI CHÚ CỦA NHÀ (đọc trước khi dùng) — find-polluter.sh
#
# Nguồn: file `find-polluter.sh` trong skill `systematic-debugging` của bộ
# superpowers (obra/superpowers) của Jesse Vincent / Prime Radiant, giấy
# phép MIT. Bản nguồn: superpowers v7.0.2, commit
# 22f0b463e7a5e579904dd6211a520321035526f7. Chép vào nhà 2026-11-27, nội
# dung script giữ nguyên văn dưới phần ghi chú này.
#
# Việc của nó: tìm test gây ô nhiễm — khi một vật phẩm lạ (file, thư mục,
# trạng thái) xuất hiện sau khi chạy cả bộ test mà không biết test nào tạo
# ra, script chạy từng file test một và dừng ở file đầu tiên tạo ra nó.
# Trong khung của skill diagnosing-bugs, nó phục vụ bước thu hẹp ở Pha 2 và
# thu hẹp không gian giả thuyết ở Pha 3 (xem references/truy-vet-nguyen-nhan-goc.md).
#
# Điều kiện và giới hạn phải biết trước khi chạy:
# - Script CHẠY test suite của dự án đích (lệnh `npm test` cho từng file) —
#   chạy nó là một hành động thực thi thật trên dự án đang chẩn đoán, không
#   phải thao tác chỉ đọc. Chỉ chạy khi dự án đích là dự án được phép chạy
#   test, và vật phẩm ô nhiễm phải đang KHÔNG tồn tại lúc bắt đầu (script
#   tự bỏ qua các file khi ô nhiễm đã có sẵn từ trước).
# - Nó mặc định hệ sinh thái Node/npm. Dự án dùng runner khác thì phải sửa
#   lệnh chạy test trong thân script trước khi dùng.
# - Script dừng ở thủ phạm đầu tiên và thoát với mã 1 khi tìm thấy; thoát 0
#   khi chạy hết mà không file nào gây ô nhiễm.
# ============================================================================
# Bisection script to find which test creates unwanted files/state
# Usage: ./find-polluter.sh <file_or_dir_to_check> <test_pattern>
# Example: ./find-polluter.sh '.git' 'src/**/*.test.ts'

set -e

if [ $# -ne 2 ]; then
  echo "Usage: $0 <file_to_check> <test_pattern>"
  echo "Example: $0 '.git' 'src/**/*.test.ts'"
  exit 1
fi

POLLUTION_CHECK="$1"
TEST_PATTERN="$2"

echo "🔍 Searching for test that creates: $POLLUTION_CHECK"
echo "Test pattern: $TEST_PATTERN"
echo ""

# Get list of test files (find . emits ./-prefixed paths, so accept the
# pattern written with or without a leading ./)
TEST_PATTERN="${TEST_PATTERN#./}"
# find -path can't match '**/' against zero directory levels, so a pattern
# like src/**/*.test.ts would skip src/top.test.ts; also try the pattern
# with '**/' collapsed to cover files directly under the base directory.
TEST_FILES=$(find . \( -path "./$TEST_PATTERN" -o -path "./${TEST_PATTERN//\*\*\//}" \) | sort -u)
if [ -z "$TEST_FILES" ]; then
  TOTAL=0
else
  TOTAL=$(printf '%s\n' "$TEST_FILES" | wc -l | tr -d ' ')
fi

echo "Found $TOTAL test files"
echo ""

COUNT=0
for TEST_FILE in $TEST_FILES; do
  COUNT=$((COUNT + 1))

  # Skip if pollution already exists
  if [ -e "$POLLUTION_CHECK" ]; then
    echo "⚠️  Pollution already exists before test $COUNT/$TOTAL"
    echo "   Skipping: $TEST_FILE"
    continue
  fi

  echo "[$COUNT/$TOTAL] Testing: $TEST_FILE"

  # Run the test
  npm test "$TEST_FILE" > /dev/null 2>&1 || true

  # Check if pollution appeared
  if [ -e "$POLLUTION_CHECK" ]; then
    echo ""
    echo "🎯 FOUND POLLUTER!"
    echo "   Test: $TEST_FILE"
    echo "   Created: $POLLUTION_CHECK"
    echo ""
    echo "Pollution details:"
    ls -la "$POLLUTION_CHECK"
    echo ""
    echo "To investigate:"
    echo "  npm test $TEST_FILE    # Run just this test"
    echo "  cat $TEST_FILE         # Review test code"
    exit 1
  fi
done

echo ""
echo "✅ No polluter found - all tests clean!"
exit 0
