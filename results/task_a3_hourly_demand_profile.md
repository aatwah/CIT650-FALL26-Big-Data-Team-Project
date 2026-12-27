# Task A3: Hourly Demand Profile

- **Source:** `file:///tmp/citibike_extracted/*.csv`
- **HDFS Output:** `hdfs://namenode:8020/citibike/results`
- **Rider types:** Member and Casual
- **Weekdays:** Monday to Friday
- **Weekends:** Saturday and Sunday
- **Measure:** Number of trip starts

## 1. Total Trip Counts

| Day Type | Rider Type | Total Trips |
| :--- | :--- | ---: |
| Weekday | casual | 2,353,239 |
| Weekday | member | 13,949,121 |
| Weekend | casual | 1,311,468 |
| Weekend | member | 4,395,507 |

## 2. Peak Hours Summary

| Day Type | Rider Type | Peak Hour | Trip Count |
| :--- | :--- | :--- | ---: |
| Weekday | casual | 17:00 - 17:59 | 223,673 |
| Weekday | member | 17:00 - 17:59 | 1,404,763 |
| Weekend | casual | 15:00 - 15:59 | 111,737 |
| Weekend | member | 15:00 - 15:59 | 339,296 |

If multiple hours have the same maximum trip count, the earliest hour is selected.

## 3. Hourly Demand Profile

### Weekday Demand

| Hour of Day | Member Trips | Casual Trips |
| :--- | ---: | ---: |
| 00:00 - 00:59 | 123,261 | 38,580 |
| 01:00 - 01:59 | 63,904 | 22,333 |
| 02:00 - 02:59 | 37,836 | 13,512 |
| 03:00 - 03:59 | 25,468 | 8,566 |
| 04:00 - 04:59 | 36,204 | 8,485 |
| 05:00 - 05:59 | 124,840 | 15,646 |
| 06:00 - 06:59 | 364,192 | 34,735 |
| 07:00 - 07:59 | 763,836 | 68,526 |
| 08:00 - 08:59 | 1,158,399 | 101,573 |
| 09:00 - 09:59 | 830,351 | 93,149 |
| 10:00 - 10:59 | 558,641 | 89,201 |
| 11:00 - 11:59 | 551,620 | 105,272 |
| 12:00 - 12:59 | 616,414 | 120,381 |
| 13:00 - 13:59 | 656,032 | 134,310 |
| 14:00 - 14:59 | 737,325 | 154,216 |
| 15:00 - 15:59 | 841,826 | 173,364 |
| 16:00 - 16:59 | 1,006,754 | 185,561 |
| 17:00 - 17:59 | 1,404,763 | 223,673 |
| 18:00 - 18:59 | 1,300,722 | 213,874 |
| 19:00 - 19:59 | 945,046 | 171,165 |
| 20:00 - 20:59 | 662,489 | 122,997 |
| 21:00 - 21:59 | 491,248 | 97,006 |
| 22:00 - 22:59 | 384,538 | 87,384 |
| 23:00 - 23:59 | 263,412 | 69,730 |

### Weekend Demand

| Hour of Day | Member Trips | Casual Trips |
| :--- | ---: | ---: |
| 00:00 - 00:59 | 101,076 | 35,557 |
| 01:00 - 01:59 | 67,208 | 25,746 |
| 02:00 - 02:59 | 44,505 | 18,222 |
| 03:00 - 03:59 | 29,623 | 12,317 |
| 04:00 - 04:59 | 20,235 | 8,545 |
| 05:00 - 05:59 | 18,837 | 5,529 |
| 06:00 - 06:59 | 39,047 | 8,892 |
| 07:00 - 07:59 | 73,394 | 15,175 |
| 08:00 - 08:59 | 127,075 | 25,530 |
| 09:00 - 09:59 | 196,518 | 43,243 |
| 10:00 - 10:59 | 254,784 | 62,919 |
| 11:00 - 11:59 | 299,666 | 81,938 |
| 12:00 - 12:59 | 325,002 | 95,741 |
| 13:00 - 13:59 | 332,329 | 103,565 |
| 14:00 - 14:59 | 337,532 | 109,676 |
| 15:00 - 15:59 | 339,296 | 111,737 |
| 16:00 - 16:59 | 332,509 | 107,834 |
| 17:00 - 17:59 | 320,561 | 99,572 |
| 18:00 - 18:59 | 304,461 | 90,655 |
| 19:00 - 19:59 | 254,447 | 75,815 |
| 20:00 - 20:59 | 194,687 | 56,648 |
| 21:00 - 21:59 | 151,690 | 43,963 |
| 22:00 - 22:59 | 128,171 | 38,763 |
| 23:00 - 23:59 | 102,854 | 33,886 |

## 4. Spark Functions Used

| Function | Purpose |
| :--- | :--- |
| to_timestamp() | Parse trip start time |
| hour() | Extract hour of day |
| dayofweek() | Identify weekdays and weekends |
| pivot() | Separate member and casual counts |
| explode() | Convert pivot columns into rows |
| Window.partitionBy() | Create four ranking groups |
| row_number() | Identify peak hours |
| sum() | Calculate total trips |
