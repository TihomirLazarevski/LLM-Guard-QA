$ErrorActionPreference = 'Stop'
python -m pip install -r requirements.txt pyinstaller
if ($LASTEXITCODE) { exit $LASTEXITCODE }
python -m unittest discover -s tests -v
if ($LASTEXITCODE) { exit $LASTEXITCODE }
python -m PyInstaller --noconfirm --onefile --windowed --name LLM-Guard-QA gui.py
if ($LASTEXITCODE) { exit $LASTEXITCODE }
Copy-Item examples dist/examples -Recurse -Force
