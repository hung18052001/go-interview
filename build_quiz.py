#!/usr/bin/env python3
# Ráp các file data/*.json thành quiz.html (nhúng dữ liệu trực tiếp, không fetch).
import json, glob, os, sys, html

HERE = os.path.dirname(os.path.abspath(__file__))
DATA = os.path.join(HERE, "data")

FILES = [
    ("ch1_b1.json", 1), ("ch1_b2.json", 1), ("ch1_b3.json", 1), ("ch1_b4.json", 1), ("ch1_b5.json", 1),
    ("ch2_b1.json", 2), ("ch2_b2.json", 2), ("ch2_b3.json", 2), ("ch2_b4.json", 2), ("ch2_b5.json", 2),
]

CH_TITLE = {1: "Chương 1 · Go core", 2: "Chương 2 · Concurrency"}

def load():
    questions = []
    missing = []
    counts = {}
    seen = set()
    for fname, ch in FILES:
        path = os.path.join(DATA, fname)
        if not os.path.exists(path):
            missing.append(fname); continue
        try:
            obj = json.load(open(path, encoding="utf-8"))
        except Exception as e:
            print(f"  !! {fname} JSON lỗi: {e}", file=sys.stderr); missing.append(fname); continue
        qs = obj.get("questions", [])
        n = 0
        for q in qs:
            t = q.get("type", "mc")
            qtext = (q.get("q") or "").strip()
            if not qtext:
                continue
            # khử trùng lặp: chỉ bỏ khi câu hỏi VÀ code trùng khít (chuẩn hoá khoảng trắng)
            code = (q.get("code") or "")
            key = " ".join((qtext + " ||| " + code).lower().split())
            if key in seen:
                continue
            seen.add(key)
            item = {
                "ch": ch,
                "type": "open" if t == "open" else "mc",
                "topic": (q.get("topic") or "").strip() or "Khác",
                "diff": q.get("difficulty") if q.get("difficulty") in ("hard", "expert") else "hard",
                "q": qtext,
                "code": (q.get("code") or "").strip("\n"),
                "options": q.get("options") or [],
                "answer": q.get("answer") if isinstance(q.get("answer"), int) else -1,
                "explain": (q.get("explain") or "").strip(),
                "model": (q.get("model") or "").strip(),
            }
            if item["type"] == "mc":
                if len(item["options"]) != 4 or not (0 <= item["answer"] <= 3):
                    # mc hỏng → chuyển thành open nếu có giải thích, nếu không bỏ
                    if item["explain"] or item["model"]:
                        item["type"] = "open"; item["options"] = []; item["answer"] = -1
                        if not item["model"]:
                            item["model"] = item["explain"]
                    else:
                        continue
            questions.append(item)
            n += 1
        counts[fname] = n
    return questions, counts, missing

def main():
    questions, counts, missing = load()
    for f, _ in FILES:
        print(f"  {f}: {counts.get(f, 0)} câu")
    if missing:
        print("  THIẾU:", ", ".join(missing), file=sys.stderr)
    total = len(questions)
    n1 = sum(1 for q in questions if q["ch"] == 1)
    n2 = sum(1 for q in questions if q["ch"] == 2)
    print(f"  => Tổng: {total} câu (Ch1={n1}, Ch2={n2})")

    tpl = open(os.path.join(HERE, "quiz_template.html"), encoding="utf-8").read()
    data_js = json.dumps(questions, ensure_ascii=False)
    # an toàn khi nhúng trong <script>
    data_js = data_js.replace("</", "<\\/").replace("\u2028", "\\u2028").replace("\u2029", "\\u2029")
    out = tpl.replace("__QUIZ_DATA__", data_js)
    out = out.replace("__N1__", str(n1)).replace("__N2__", str(n2)).replace("__TOTAL__", str(total))
    open(os.path.join(HERE, "quiz.html"), "w", encoding="utf-8").write(out)
    print("  quiz.html:", len(out), "bytes")

if __name__ == "__main__":
    main()
