import py_compile
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent


def test_scripts_compile():
    for script in ["ToDoList.py", "Random.py", "Bankacc.py", "age.py"]:
        py_compile.compile(str(ROOT / script), doraise=True)
