# SETUP_WINDOWS.md -- rebuilding the cear_8903 toolchain after an Anaconda wipe (2026-10-11, chat v1.0.15)

The conda.exe flash-and-crash loop on Windows comes from a stale AutoRun hook in the Command Processor registry key and/or a
duplicated activate script; a clean Miniconda install without PATH integration avoids both. Everything below runs in an ordinary
cmd window opened as your user (not Administrator) unless stated.

## 0. Before installing: clear the hooks that the old Anaconda left behind
```bat
reg query "HKCU\Software\Microsoft\Command Processor" /v AutoRun
reg delete "HKCU\Software\Microsoft\Command Processor" /v AutoRun /f
rmdir /s /q "%USERPROFILE%\.conda"
rmdir /s /q "%USERPROFILE%\anaconda3"
del "%USERPROFILE%\.condarc"
```
(The first line only shows what is there; the delete lines return an error if the item is already gone, which is fine.)

## 1. Install Miniconda (user-level, no PATH)
Download Miniconda3-latest-Windows-x86_64.exe from https://docs.conda.io/en/latest/miniconda.html and run it with
"Just Me", default folder %USERPROFILE%\miniconda3, and BOTH boxes "Add to PATH" and "Register as default Python" UNCHECKED.
Silent alternative from a cmd window in the Downloads folder:
```bat
start /wait "" Miniconda3-latest-Windows-x86_64.exe /InstallationType=JustMe /AddToPath=0 /RegisterPython=0 /S /D=%USERPROFILE%\miniconda3
```
Open the new "Anaconda Prompt (miniconda3)" from the Start menu for everything below. Do NOT run `conda init cmd.exe`;
that is what writes the AutoRun hook.

## 2. Create the geo environment
```bat
cd C:\Users\TimothyLeung\cear_8903_repo
git pull --ff-only
conda config --set channel_priority strict
conda config --set auto_activate_base false
conda env create -f environment.yml
conda activate geo
python -c "import pandas, geopandas, netCDF4, harmony, matplotlib; print(pandas.__version__, geopandas.__version__)"
```
If `conda env create` is slow on the solver, install mamba first (`conda install -n base -c conda-forge mamba`) and use
`mamba env create -f environment.yml`. If anything in the pip layer fails, `pip install -r requirements.txt` repeats only the pure-Python part.

## 3. Restore the credentials (user environment variables; the scripts read os.environ, then HKCU\Environment)
```bat
setx GA511_KEY fd4ab3b1d35643008db50d9ba510faa2
setx AIRNOW_KEY 2306B115-0D13-45F9-8B77-6670A4BD798E
setx AQS_EMAIL tleung37@gatech.edu
setx AQS_KEY ochrewolf95
setx CENSUS_KEY 69c9594a7715edef7d978f26e17d9455460dc23c
setx OPENTOPO_KEY eccb9de0629ce6a5f4140354448592f8
setx GOOGLE_MAPS_API_KEY AIzaSyCSOS3YlxmwzOmrNHG7XeldL1S22FeGVTU
setx EARTHDATA_TOKEN "<paste the JWT from the 2026-10-01 message>"
setx PURPLEAIR_READ_KEY "<your PurpleAir read key>"
```
Close and reopen the prompt after setx. The Earthdata token was issued 2026-10-01 and expires 2026-11-29 (exp field); regenerate at
https://urs.earthdata.nasa.gov before then.

## 4. Smoke tests (each prints 'selftest ok')
```bat
conda activate geo
cd C:\Users\TimothyLeung\cear_8903_repo
python hh_source_split.py selftest
python hh_figures_v2.py selftest
python hh_tada_dose.py selftest
python hh_wind_audit.py selftest
```

## 5. Things that are NOT in the environment
- LaTeX: compile on Overleaf (the local MiKTeX lacked tocloft.sty). If MiKTeX is reinstalled, install tocloft, tcolorbox, microtype, stfloats.
- The GA511 poll is a Windows Task Scheduler job ("GA511 poll") that calls `ga511_poll.py` every 5 minutes; re-create it pointing at
  `%USERPROFILE%\miniconda3\envs\geo\python.exe`.
- Raw data live off-repo (E:\cear_8903, Dropbox ...\CS8903_CEAR\drakewell); the scripts take paths as arguments.
