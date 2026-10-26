@echo off
setlocal
if not exist .git exit /b 1
if not exist met\hm51_support mkdir met\hm51_support
python hm51_support.py --selftest > met\hm51_support\selftest_local.txt 2>&1
if errorlevel 1 exit /b 1
python hm51_support.py --apply > met\hm51_support\run.txt 2>&1
if errorlevel 1 exit /b 1
python hh_tex_hygiene.py > met\hm51_support\hygiene1.txt 2>&1
if errorlevel 1 exit /b 1
pdflatex -halt-on-error -interaction=nonstopmode hh_preliminary_analysis.tex > met\hm51_support\compile1.txt 2>&1
if errorlevel 1 exit /b 1
python hh_tex_hygiene.py > met\hm51_support\hygiene2.txt 2>&1
if errorlevel 1 exit /b 1
pdflatex -halt-on-error -interaction=nonstopmode hh_preliminary_analysis.tex > met\hm51_support\compile2.txt 2>&1
if errorlevel 1 exit /b 1
python -c "from pathlib import Path; import re; s=Path('hh_preliminary_analysis.tex').read_text(encoding='utf-8').splitlines(); a=Path('hh_preliminary_analysis.log').read_text(encoding='utf-8',errors='replace').splitlines(); ids=[i for i,l in enumerate(a) if re.search(r'Warning:|Overfull|Underfull|^!',l)]; out=[]; [out.append('\n'.join(a[max(0,i-1):i+5])) for i in ids]; nums=sorted(set(int(n) for x in out for n in re.findall(r'(?:input line|at lines?)\s+(\d+)',x))); out.extend('\n'.join(str(j+1)+': '+s[j] for j in range(max(0,n-3),min(len(s),n+2))) for n in nums); Path('met/hm51_support/warning_context.txt').write_text('\n\n'.join(out) if out else 'No matched warnings.',encoding='utf-8')"
if errorlevel 1 exit /b 1
type met\hm51_support\warning_context.txt
set "HM51FILES=hm51_support.py run_HM51.cmd hh_preliminary_analysis.tex hh_preliminary_analysis.pdf hh_preliminary_analysis.log literature/READING_NOTES_v1.md literature/METHOD_NOTES_v1.md met/hm51_support"
git add -f -- %HM51FILES%
if errorlevel 1 exit /b 1
git diff --cached --stat -- %HM51FILES%
git commit --only -m "HM51 support bounds and weather SIGNPOST panels; no refit; warning review and visual QA pending" -- %HM51FILES%
if errorlevel 1 exit /b 1
git pull --rebase --autostash origin main
if errorlevel 1 exit /b 1
git push origin main
if errorlevel 1 exit /b 1
echo Development checkpoint only. No Dropbox mirror. Review warnings and PDF before release.
endlocal
