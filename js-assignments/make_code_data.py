# Run: python make_code_data.py  (after adding or editing files in the assignments folder)
import os, json
d = "assignments"
code = {}
for n in sorted(os.listdir(d)):
    if n.lower().endswith((".html", ".htm")):
        code[n] = open(os.path.join(d, n), encoding="utf-8", errors="replace").read().replace("\r\n", "\n")
open("code-data.js", "w", encoding="utf-8").write("window.CODE = " + json.dumps(code, ensure_ascii=False).replace("</", "<\\/") + ";\n")
print("Updated code-data.js with", len(code), "files")
