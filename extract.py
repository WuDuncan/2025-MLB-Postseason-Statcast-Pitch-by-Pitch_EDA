import json
import sys

nb_path = r'c:\Users\frank\OneDrive\桌面\NEU\ALY6040\Module1\ALY6040_Module1.ipynb'
try:
    with open(nb_path, 'r', encoding='utf-8') as f:
        nb = json.load(f)
    
    code_cells = []
    has_chinese = False
    
    for i, cell in enumerate(nb.get('cells', [])):
        if cell.get('cell_type') == 'code':
            source = "".join(cell.get('source', []))
            code_cells.append(f"# Cell {i+1}\n{source}\n")
            
            # Simple check for Chinese characters
            for char in source:
                if '\u4e00' <= char <= '\u9fff':
                    has_chinese = True
                    break
                    
    print("HAS_CHINESE: " + str(has_chinese))
    print("\n--- CODE EXTRACT ---")
    print("\n".join(code_cells))
    
except Exception as e:
    print("Error:", e)
