import json
import ast
import sys

def check_notebook(filename):
    try:
        with open(filename, 'r') as f:
            nb = json.load(f)
    except Exception as e:
        print(f"Error loading notebook: {e}")
        return

    for i, cell in enumerate(nb.get('cells', [])):
        if cell.get('cell_type') == 'code':
            source = "".join(cell.get('source', []))
            try:
                ast.parse(source)
                print(f"Cell {i} (index): OK")
            except SyntaxError as e:
                print(f"Cell {i} (index): SyntaxError: {e}")
                print(f"  Line {e.lineno}: {e.text.strip() if e.text else '?'}")

if __name__ == "__main__":
    if len(sys.argv) > 1:
        check_notebook(sys.argv[1])
    else:
        print("Usage: python check_notebook.py <notebook_path>")
