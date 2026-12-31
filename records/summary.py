#!/usr/bin/env python3
"""records/games/ の対局の記録を数えて、READMEの表を作る。標準ライブラリだけで動く。

使い方: python3 records/summary.py
"""
import csv, gzip, json, os

HERE = os.path.dirname(os.path.abspath(__file__))


def load(name):
    with gzip.open(os.path.join(HERE, "games", name), "rt", encoding="utf-8") as f:
        return {g["id"]: g for g in map(json.loads, f)}


def won(games):
    return {i for i, g in games.items() if g["winner"] == "us"}


def main():
    group = None
    for row in csv.DictReader(open(os.path.join(HERE, "games", "index.tsv"), encoding="utf-8"), delimiter="\t"):
        games = load(row["file"])
        wins = won(games)
        declared = sum(games[i]["end"] == "declaration" for i in wins)
        # 基準の対局(方針A)で勝ち、この対局で勝てなかった局面の数
        lost = "−" if row["compare"] == "base" else len((won(load(row["compare"])) & games.keys()) - wins)
        if row["group"] != group:
            group = row["group"]
            print(f"\n**{group}**\n\n| ファイル | 条件 | 局面 | 勝ち | うち宣言 | うち詰み | 落とした勝ち |\n|---|---|---|---|---|---|---|")
        print(f"| `{row['file'][:-9]}` | {row['condition']} | {len(games)} | {len(wins)} | {declared} | {len(wins) - declared} | {lost} |")


if __name__ == "__main__":
    main()
