"""hh_notes_split.py v0.1 -- CEAR CS 8903, 2026-10-14. literature/READING_NOTES_v1.md is the page-anchored literature log. Sections AN..AZ
(2026-10-14) are method and data notes (count/night v2, screens, block length, Bayesian window contrast, TeX audits, Reading rulings) written
under that heading by mistake. This script moves every section whose header is '## XX.' with XX in AN..AZ to literature/METHOD_NOTES_v1.md
(created or appended), leaves one pointer line in READING_NOTES where they stood, and refuses to run twice. Usage: python hh_notes_split.py [--selftest]"""
import re, sys, os
SRC = "literature/READING_NOTES_v1.md"; DST = "literature/METHOD_NOTES_v1.md"
MOVE = {"AN", "AO", "AP", "AQ", "AR", "AS", "AT", "AU", "AV", "AW", "AX", "AY", "AZ"}
def split(text):
    parts = re.split(r"(?m)^(?=## [A-Z]{1,2}\. )", text); keep, move = [], []
    for p in parts:
        m = re.match(r"## ([A-Z]{1,2})\. ", p)
        (move if (m and m.group(1) in MOVE) else keep).append(p)
    return keep, move
def main():
    t = open(SRC, encoding="utf-8").read().replace("\r\n", "\n")
    if "moved to METHOD_NOTES_v1.md" in t: sys.exit("already split -- nothing done")
    keep, move = split(t); assert move, "no AN..AZ sections found"
    ids = [re.match(r"## ([A-Z]{1,2})\.", p).group(1) for p in move]
    pointer = f"## AN--AZ. Method and data notes of 2026-10-14 ({', '.join(ids)}) moved to METHOD_NOTES_v1.md; this file is the literature log (page-anchored, quoted).\n\n"
    head = "# METHOD_NOTES_v1.md -- CEAR CS 8903. Method, data and manuscript-audit notes (moved from READING_NOTES_v1.md on 2026-10-14; sections keep their letters).\n\n"
    os.makedirs("literature", exist_ok=True)
    open(DST, "a" if os.path.exists(DST) else "w", encoding="utf-8", newline="\n").write((head if not os.path.exists(DST) else "") + "".join(move))
    open(SRC, "w", encoding="utf-8", newline="\n").write("".join(keep) + pointer)
    print(f"moved {len(move)} sections ({', '.join(ids)}) to {DST}; pointer left in {SRC}")
def selftest():
    t = "# head\n\n## R. lit\nx\n\n## AN. method\ny\n\n## AZ. rulings\nz\n\n## BA. lit again\nw\n"
    keep, move = split(t); assert [re.match(r"## ([A-Z]{1,2})", p).group(1) for p in move] == ["AN", "AZ"], move
    assert "".join(keep).startswith("# head") and "## BA." in "".join(keep) and "## R." in "".join(keep); print("selftest ok")
if __name__ == "__main__":
    selftest() if "--selftest" in sys.argv else main()
