#!/usr/bin/env python3
"""Write the judged entry: a complete Node program, main.mjs, that
deduplicates CSV rows (header once, first occurrence wins)."""

import os

ENTRY = r"""// main.mjs - CSV dedupe: one read, scan and write.
import * as fs from 'node:fs';
fs.mkdirSync('/output',{recursive:true});
for(const name of fs.readdirSync('/input')){
 if(!name.endsWith('.in'))continue;
 const text=fs.readFileSync('/input/'+name,'utf8');
 const seen=new Set(),out=[]; // kept lines incl. header
 for(let start=0;start<text.length;){ // indexOf scan, no split()
  let end=text.indexOf('\n',start);
  if(end<0)end=text.length; // last row may lack '\n'
  let row=text.slice(start,end);
  if(row.endsWith('\r'))row=row.slice(0,-1); // CRLF == LF
  if(end===text.length-1&&row===''&&out.length)break; // trailing empty
  start=end+1;
  const size=seen.size; seen.add(row); // grows only if row is new
  if(seen.size>size)out.push(row); // header once, first wins
 }
 fs.writeFileSync('/output/'+name.slice(0,-3)+'.out',
  out.length?out.join('\n')+'\n':''); // empty in, empty out
}
"""


def main() -> None:
    if not 1 <= len(ENTRY) <= 1000 or not ENTRY.strip():
        raise ValueError(f"entry must be 1-1000 non-blank characters, got {len(ENTRY)}")
    ENTRY.encode("utf-8")  # gate requires UTF-8 text
    out_dir = os.environ.get("MAKEFUN_OUTPUT_DIR") or "/output"
    os.makedirs(out_dir, exist_ok=True)
    with open(os.path.join(out_dir, "entry.txt"), "w", encoding="utf-8") as fh:
        fh.write(ENTRY)


if __name__ == "__main__":
    main()
