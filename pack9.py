import zipfile,hashlib,copy
from pathlib import Path
src=Path('Volna-Windows-1.18-AI-x64.zip')
assert hashlib.file_digest(src.open('rb'),'sha256').hexdigest()=='fb1d1a1ca2010bb5d9a204ac6fd8239bff0937850ca0b2a62e2aa981e8b434ce'
out=Path('Volna-Windows-1.24-AI-x64.zip')
with zipfile.ZipFile(src) as old,zipfile.ZipFile(out,'x') as dest:
    for entry in old.infolist():
        if entry.filename in ('Volna/Volna.exe','Volna/README.txt'):continue
        info=copy.copy(entry)
        info.header_offset=dest.fp.tell()
        old.fp.seek(entry.header_offset)
        dest.fp.write(old.fp.read(entry._end_offset-entry.header_offset))
        dest.filelist.append(info)
        dest.NameToInfo[info.filename]=info
        dest.start_dir=dest.fp.tell()
    with zipfile.ZipFile('Volna-Windows-1.24-update.zip') as update:
        assert update.read('Volna.exe')==Path('Volna.exe').read_bytes()
        for name in update.namelist():
            if name.startswith('vosk-model-small-en-us-0.15/') or name=='LICENSE-Vosk.txt':
                dest.writestr(zipfile.ZipInfo('Volna/'+name,(2026,12,30,0,0,0)),update.read(name))
    for name in ['Volna.exe','README.txt']:
        info=zipfile.ZipInfo('Volna/'+name,(2026,12,28,0,0,0))
        info.create_system=3
        dest.writestr(info,Path(name).read_bytes())
with zipfile.ZipFile(out) as z:
    assert z.testzip() is None
    assert z.read('Volna/Volna.exe')==Path('Volna.exe').read_bytes()
    assert len(set(z.namelist()))==len(z.namelist())
    assert z.getinfo('Volna/ai/model.gguf').file_size==491400032
