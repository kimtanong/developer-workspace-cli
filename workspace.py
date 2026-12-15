import argparse
import json
from pathlib import Path
import shutil

def inspect(root, required, tools):
    root=root.resolve(strict=True)
    if not root.is_dir(): raise ValueError('Workspace must be a directory')
    files={}
    for name in required:
        p=Path(name)
        if p.is_absolute() or '..' in p.parts or not p.parts:
            raise ValueError('Require a relative path inside the workspace')
        target=root/p
        resolved=target.resolve()
        if root not in resolved.parents or target.is_symlink():
            raise ValueError('Path outside workspace or symlink')
        files[name]=resolved.is_file()
    executables={}
    for name in tools:
        if not name or any(c in name for c in ('/','\\')):
            raise ValueError('Use executable names, not paths')
        executables[name]=shutil.which(name) is not None
    return {'files':files,'tools':executables,'ready':all(files.values()) and all(executables.values())}

def main():
    p=argparse.ArgumentParser(description='Read-only workspace readiness checks')
    p.add_argument('root',type=Path); p.add_argument('--require',action='append',default=[])
    p.add_argument('--tool',action='append',default=[])
    a=p.parse_args()
    try:
        result=inspect(a.root,a.require or ['README.md'],a.tool)
    except (OSError,ValueError,RuntimeError) as e:
        p.exit(2,str(e)+'\n')
    print(json.dumps(result,indent=2)); return int(not result['ready'])

if __name__=='__main__':
    raise SystemExit(main())
