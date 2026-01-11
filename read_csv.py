import csv
from collections import defaultdict

# 各参加者のスコアを保存する辞書
scores_dict = defaultdict(list)

with open('課題2.csv', encoding='utf-8') as csvfile:
    reader = csv.reader(csvfile)
    header = next(reader)  # 1行目をスキップ

    for row in reader:
        name = row[0]
        score = int(row[3])  # 4列目（スコア）を数字として取得
        scores_dict[name].append(score)

# 集計表示
for name, scores in scores_dict.items():
    average = sum(scores) / len(scores)
    maximum = max(scores)
    minimum = min(scores)
    print(f"{name}の平均: {average:.2f}, 最高点: {maximum}, 最低点: {minimum}")