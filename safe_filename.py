import argparse, re, unicodedata
def safe_filename(name, sep="-", max_len=80):
    if "." in name:
        stem,ext=name.rsplit(".",1); ext="."+re.sub(r"[^A-Za-z0-9]","",ext).lower()
    else: stem,ext=name,""
    stem=unicodedata.normalize("NFKD",stem).encode("ascii","ignore").decode()
    stem=re.sub(r"[^A-Za-z0-9]+",sep,stem).strip(sep).lower() or "untitled"
    return stem[:max(1,max_len-len(ext))].strip(sep)+ext
def main(argv=None):
    p=argparse.ArgumentParser(description="Make a safe filename")
    p.add_argument("name",nargs="+"); p.add_argument("--sep",default="-")
    a=p.parse_args(argv); print(safe_filename(" ".join(a.name),a.sep)); return 0
if __name__=="__main__": raise SystemExit(main())
