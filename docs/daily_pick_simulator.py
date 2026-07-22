"""
ESFP(Koji氏)でmbti_action_mapping.jsonを実際に動かすプロトタイプ。

1. ユーザーのMBTI4文字から候補ルールプールを組み立てる
2. 複数日分、ユーザーが「3つ選ぶ」動きをシミュレートする(意図的にF資質を避ける想定)
3. 毎日のtrait別カウント(常時表示相当)を出力する
4. カウントが偏ったら、AI提案ロジックが働くことを確認する
"""
import json
import random

random.seed(42)

USER_TYPE = "ESFP"

with open("mbti_action_mapping.json", encoding="utf-8") as f:
    data = json.load(f)

DAILY_PICK = data["selection_rule"]["daily_pick_count"]
letters = list(USER_TYPE)
traits = {t["id"]: t for t in data["traits"] if t["id"] in letters}

print(f"=== {USER_TYPE} タイプ 候補プール ===")
pool = []
for letter in letters:
    t = traits[letter]
    print(f"[{letter}] {t['name_ja']}({t['dichotomy']}) - {t['summary']}")
    for i, r in enumerate(t["rules"], 1):
        rule_id = f"{letter}-{i}"
        pool.append({"id": rule_id, "trait": letter, "text": r})
        print(f"   {rule_id}: {r}")

print(f"\n候補ルール総数: {len(pool)} 件 / 1日に選ぶ数: {DAILY_PICK} 件\n")


def check_imbalance(counts):
    total = sum(counts.values())
    if total < 5:
        return None
    avg = total / len(counts)
    weakest = min(counts, key=counts.get)
    if counts[weakest] < avg * 0.5:
        return weakest
    return None


def pick_day(bias, boost_trait=None):
    weights = dict(bias)
    if boost_trait:
        weights[boost_trait] += 0.35
    remaining = pool[:]
    chosen = []
    for _ in range(DAILY_PICK):
        w = [weights[c["trait"]] for c in remaining]
        total_w = sum(w)
        r = random.uniform(0, total_w)
        upto = 0
        for i, c in enumerate(remaining):
            upto += w[i]
            if upto >= r:
                chosen.append(remaining.pop(i))
                break
    return chosen


# Fをあえて避けがちなユーザー行動を再現(体感を確かめるための意図的な偏り)
bias_pattern = {"E": 0.4, "S": 0.3, "F": 0.05, "P": 0.25}

counts = {l: 0 for l in letters}
suggested_trait = None

for day in range(1, 11):
    chosen = pick_day(bias_pattern, suggested_trait)
    for c in chosen:
        counts[c["trait"]] += 1

    print(f"--- Day {day} ---")
    for c in chosen:
        print(f"  選択: [{c['trait']}] {c['text']}")

    display_counts = {f"{traits[l]['name_ja']}({l})": counts[l] for l in letters}
    print(f"  現在のカウント(常時表示): {display_counts}")

    suggested_trait = check_imbalance(counts)
    if suggested_trait:
        t = traits[suggested_trait]
        print(f"  ⚠ 偏り検知 → AI提案: 「{t['name_ja']}」のアクションが少なめです。次はこれを試してみませんか?")
        for r in t["rules"]:
            print(f"     - {r}")
    print()

print("=== 最終カウント ===")
for l in letters:
    print(f"{traits[l]['name_ja']}({l}): {counts[l]}")
