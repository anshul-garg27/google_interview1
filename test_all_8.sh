#!/bin/bash
# Run all 8 test cases individually

echo "Running all 8 comprehensive test cases..."
echo "=========================================="

for i in {1..8}; do
    echo ""
    echo "Test $i:"
    if [ -f "test${i}.txt" ]; then
        python3 spiral_collection.py < "test${i}.txt"
    else
        echo "  test${i}.txt not found"
    fi
done
