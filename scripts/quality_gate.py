"""Executable technical gates; not a proof certification."""
import argparse, json, subprocess, sys
from pathlib import Path
from bs4 import BeautifulSoup
ROOT=Path(__file__).resolve().parents[1]
def require(condition,message):
    if not condition: raise RuntimeError(message)
def run(*cmd):
    print("+",*cmd,flush=True)
    subprocess.run(cmd,cwd=ROOT,check=True)
def main():
    p=argparse.ArgumentParser()
    p.add_argument("--batch",choices=["part01","textbook"],default="textbook")
    p.add_argument("--stage",choices=["development","integration"],default="development")
    p.add_argument("--structure-only",action="store_true",help="Partial check, not a full gate")
    args=p.parse_args()
    ledger=json.loads((ROOT/"tasks"/(args.batch+".json")).read_text())
    tasks=ledger["tasks"]; ids=[t["id"] for t in tasks]
    require(len(ids)==len(set(ids)),"Duplicate task IDs")
    seen=set()
    for t in tasks:
        require(set(t["depends"])<=seen,"Invalid dependency order: "+t["id"])
        require(t["status"] in {"ready","pending","running","complete","blocked"},"Invalid status")
        if t["status"]=="complete":
            require(all(next(x for x in tasks if x["id"]==d)["status"]=="complete" for d in t["depends"]),"Incomplete dependency")
            require(bool(t.get("evidence")),"Missing completion evidence")
        seen.add(t["id"])
    manifest=json.loads((ROOT/"src/manifest.json").read_text())
    chapters=manifest["chapters"]; nums=[c["number"] for c in chapters]
    require(len(nums)==len(set(nums)),"Duplicate chapter numbers")
    require(manifest["author"]=="UM Chanpiset","Author metadata changed")
    require(set(nums)<={1,19,*ledger["chapters"]},"Chapter outside authorized scope")
    if args.stage=="integration":
        require(set(range(1,31) if args.batch=="textbook" else range(1,7))<=set(nums),"Chapter coverage incomplete")
        if args.batch=="textbook":
            require({x["letter"] for x in manifest.get("appendices",[])}==set("ABCDEFGH"),"Appendix coverage incomplete")
        require(all(t["status"]=="complete" for t in tasks if t["id"] not in {"integrated-preview","final-preview","author-review"}),"Incomplete prerequisite tasks")
    for c in chapters:
        source=ROOT/"src"/c["source"]
        require(source.is_file(),"Missing source "+str(source))
        soup=BeautifulSoup(source.read_text(),"html.parser")
        require("UM Chanpiset" not in soup.get_text(),"Chapter authorship violation")
        ids=[e["id"] for e in soup.select("[id]")]
        require(len(ids)==len(set(ids)),"Duplicate source IDs "+str(source))
        if c["number"] in ledger["chapters"] and c["number"] not in {1,19}:
            require((ROOT/"tests"/f"chapter{c['number']:02}.py").is_file(),"Missing chapter tests")
            require((ROOT/"audits"/f"chapter{c['number']:02}-review.md").is_file(),"Missing review record")
    for x in manifest.get("appendices",[]):
        letter=x["letter"]
        require(letter in "ABCDEFGH" and len(letter)==1,"Invalid appendix")
        require((ROOT/"src"/x["source"]).is_file(),"Missing appendix source")
        require("UM Chanpiset" not in BeautifulSoup((ROOT/"src"/x["source"]).read_text(),"html.parser").get_text(),"Appendix authorship violation")
        require((ROOT/"tests"/f"appendix{letter}.py").is_file(),"Missing appendix test")
        require((ROOT/"audits"/f"appendix{letter}-review.md").is_file(),"Missing appendix review")
    require(len({x["letter"] for x in manifest.get("appendices",[])})==len(manifest.get("appendices",[])),"Duplicate appendix")
    print("Structure checks passed; mathematical review remains separate.")
    if args.structure_only:
        print("PARTIAL CHECK ONLY"); return
    run(sys.executable,"build.py")
    run("node","tests/numerical_test.js")
    run(sys.executable,"tests/generated.py")
    run(sys.executable,"tests/chapter01.py")
    for n in sorted((set(nums)&set(ledger["chapters"]))-{1,19}):
        run(sys.executable,f"tests/chapter{n:02}.py")
    for x in manifest.get("appendices",[]):
        run(sys.executable,f"tests/appendix{x['letter']}.py")
    run(sys.executable,"tests/all_chapters.py")
    run(sys.executable,"tests/appendix_infrastructure.py")
    print("Technical checks passed; consult academic and deployment gates.")
if __name__=="__main__":
    main()
