import os
import shutil
from pathlib import Path

class CleanupHandler:
    def __init__(self, target_dir: str):
        self.target = Path(target_dir)
        self.extensions = {'.tmp', '.log', '.bak'}

    def purge_debris(self) -> dict:
        report = {'removed': 0, 'errors': 0}
        if not self.target.exists():
            return report

        for item in self.target.iterdir():
            try:
                if item.suffix in self.extensions:
                    if item.is_file():
                        item.unlink()
                    else:
                        shutil.rmtree(item)
                    report['removed'] += 1
            except Exception:
                report['errors'] += 1
        return report

    def reorganize_workspace(self, structure: dict) -> None:
        for folder, files in structure.items():
            path = self.target / folder
            path.mkdir(exist_ok=True)
            for file in files:
                src = self.target / file
                if src.exists():
                    shutil.move(str(src), str(path / file))

if __name__ == '__main__':
    handler = CleanupHandler('./workspace')
    handler.purge_debris()
    handler.reorganize_workspace({'logs': ['app.log'], 'backups': ['data.bak']})