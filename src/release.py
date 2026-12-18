"""Package or verify the research release, without third-party packages."""
from pathlib import Path
from hashlib import sha256
from zipfile import ZipFile,ZIP_DEFLATED
import sys
base=Path(__file__).resolve().parents[1]
manifest=base/'SHA256SUMS'
def digest(p):return sha256(p.read_bytes()).hexdigest()
def check():
    lines=manifest.read_text(encoding='utf8').splitlines()
    for line in lines:
        assert digest(base/line[66:])==line[:64],line[66:]
    print(len(lines),'manifest entries verified')
if sys.argv[1:]==['--build']:
    files=[p for p in sorted(base.rglob('*')) if p.is_file() and p!=manifest and
           not set(p.relative_to(base).parts).intersection({'.git','node_modules','.venv','__pycache__','.pytest_cache'}) and
           p.suffix not in {'.pyc','.aux','.log','.out','.xdv','.synctex','.tmp'}]
    manifest.write_text(''.join(f'{digest(p)}  {p.relative_to(base).as_posix()}\n' for p in files),encoding='utf8',newline='\n')
    check()
    path=base.parent/'arithmetic-tensor-geometry-phase2.zip'
    with ZipFile(path,'w',ZIP_DEFLATED,compresslevel=8) as z:
        for p in files+[manifest]:
            z.write(p,'phase2/'+p.relative_to(base).as_posix())
    with ZipFile(path) as z:
        assert z.testzip() is None and len(z.namelist())==len(files)+1
    print(path,path.stat().st_size,digest(path))
else:check()
