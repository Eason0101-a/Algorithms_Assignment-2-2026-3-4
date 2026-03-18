# 時間複雜度的實證觀察：基於 Python 排序演算法實作之效能分析

Empirical Observation of Time Complexity: Performance Analysis Based on Python Sorting Algorithms

## 題目
- 實作 `Insertion Sort`、`Bubble Sort`、`Quick Sort`
- 進行時間複雜度的實證觀察（Empirical Observation）

## 檔案說明
- `assignment2_sort.py`
  - 包含三種排序演算法實作
  - 使用隨機整數資料進行基準測試（benchmark）
  - 每個輸入大小執行多次，取中位數時間
  - 輸出各演算法在不同 `n` 的耗時與 `t(2n)/t(n)` 倍率

## 執行方式
在此資料夾打開終端機，執行：

```bash
python assignment2_sort.py
```

## 實驗設計
- Input sizes: `200, 400, 800, 1600, 3200`
- 每個大小重複 `5` 次，取中位數
- 資料分佈：`[-1,000,000, 1,000,000]` 隨機整數

## 結果解讀重點
- 若演算法趨近 `O(n^2)`，當 `n` 加倍時，時間倍率 `t(2n)/t(n)` 會接近 `4`
- 若演算法趨近 `O(n log n)`，當 `n` 加倍時，時間倍率通常接近 `2` 到 `2.5`

## 預期觀察
- `Insertion Sort`：通常接近 `O(n^2)`
- `Bubble Sort`：通常接近 `O(n^2)`
- `Quick Sort`：平均情況通常接近 `O(n log n)`

## 本機實測結果（2026-03-18）

| Algorithm | n=200 | n=400 | n=800 | n=1600 | n=3200 |
| --- | --- | --- | --- | --- | --- |
| InsertionSort | 0.000477s | 0.001823s | 0.007685s | 0.030205s | 0.126384s |
| BubbleSort | 0.000959s | 0.003850s | 0.017025s | 0.069556s | 0.285529s |
| QuickSort | 0.000083s | 0.000205s | 0.000442s | 0.001037s | 0.002223s |

`t(2n)/t(n)`：
- InsertionSort：`3.82, 4.21, 3.93, 4.18`
- BubbleSort：`4.01, 4.42, 4.09, 4.11`
- QuickSort：`2.49, 2.15, 2.35, 2.14`

觀察結論：
- InsertionSort 與 BubbleSort 在輸入加倍時，時間倍率大約落在 `4` 附近，符合 `O(n^2)`。
- QuickSort 的時間倍率約 `2.1` 到 `2.5`，符合平均情況 `O(n log n)` 的特徵。
- 隨著資料規模上升，QuickSort 的效能優勢明顯擴大。

## 報告可用敘述（可直接引用）
在本次實驗中，`Insertion Sort` 與 `Bubble Sort` 的時間成長在輸入規模加倍時呈現接近 4 倍的趨勢，符合二次時間複雜度 `O(n^2)` 的特性；而 `Quick Sort` 的成長倍率明顯較低，接近 `O(n log n)` 的理論預期。整體而言，當資料規模變大時，`Quick Sort` 的效率優勢會越來越明顯。
