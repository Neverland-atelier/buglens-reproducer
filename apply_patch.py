import difflib
import json
import os

with open("diagnostico_ia.json", "r", encoding="utf-8") as f:
    d = json.load(f)

archivo = d.get("archivo_afectado", "")
if os.path.exists(archivo) and d.get("archivo_corregido"):
    with open(archivo, "r", encoding="utf-8") as f:
        original_lines = f.read().splitlines()
    fixed_text = d["archivo_corregido"].strip() + "\n"
    fixed_lines = fixed_text.splitlines()
    diff_lines = list(
        difflib.unified_diff(
            original_lines,
            fixed_lines,
            fromfile=f"{archivo} (original)",
            tofile=f"{archivo} (patched)",
            lineterm="",
        )
    )
    with open("patch_diff.txt", "w", encoding="utf-8") as df:
        df.write("\n".join(diff_lines) if diff_lines else "# No line changes detected")
    with open(archivo, "w", encoding="utf-8") as f:
        f.write(fixed_text)
    os.makedirs("tests", exist_ok=True)
    ext = "js" if d.get("lenguaje") == "javascript" else "py"
    src_test = f"test_bug.{ext}"
    issue_num = os.environ.get("ISSUE_NUM", "0")
    dst_test = f"tests/test_issue_{issue_num}.{ext}"
    if os.path.exists(src_test):
        os.rename(src_test, dst_test)
    print("PATCH_APPLIED=true")
    print(f"TEST_PATH={dst_test}")
else:
    print("PATCH_APPLIED=false")
