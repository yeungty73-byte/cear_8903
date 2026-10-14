r"""patch_figures_v392.py -- 2026-10-14 CEAR v1.0.22: hh_figures.py v3.9.1 -> v3.9.2. Three audit findings from TL's run, three anchored edits.
(1) SyntaxWarning: the v3.9.1 stamp put a bare \le in a non-raw docstring; written as the words `le to leq'.
(2) fig_rose FLAG n_small ('sP' 5.2 pt): the nested subscript \beta_{sP} in the note; written \beta(s,P), same object, one level.
(3) fig_ladder FLAG n_collisions=3: the S7 label wraps to two lines with linespacing 1.0 and the PM$_{2.5}$ line box is taller than a
    plain line, so the lines overprint; label linespacing 1.0 -> 1.25 on the row labels (one line) -- nothing moves horizontally.
Refuses v3.9.2.
"""
P = "hh_figures.py"; t = open(P, encoding="utf-8").read()
assert "hh_figures.py v3.9.1 (" in t and "v3.9.2" not in t, "input is not hh_figures.py v3.9.1"
A1 = "hh_figures.py v3.9.1 (\\le->\\leq for mathtext; "
assert t.count(A1) == 1, "stamp not found"; t = t.replace(A1, "hh_figures.py v3.9.2 (le to leq for mathtext; beta(s,P); ladder linespacing; ")
A2 = "\\\\beta_{sP}|\\\\leq30"
assert t.count(A2) == 1, f"rose beta anchor not found once ({t.count(A2)})"; t = t.replace(A2, "\\\\beta(s,P)|\\\\leq30")
A3 = '        ax.text(0.19, yy, "\\n".join(textwrap.wrap(lab, 26)), va="center", fontsize=FS, color=INK, linespacing=1.0)'
assert t.count(A3) == 1, f"ladder label line not found once ({t.count(A3)})"
t = t.replace(A3, '        ax.text(0.19, yy, "\\n".join(textwrap.wrap(lab, 26)), va="center", fontsize=FS, color=INK, linespacing=1.25)')
open(P, "w", encoding="utf-8", newline="\n").write(t); print("hh_figures.py -> v3.9.2")
