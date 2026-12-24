#!/usr/bin/env python3
"""Discover public AI projects from GitHub and Hugging Face.
Only adds candidates with public project pages; pricing is never guessed as free.
"""
import json, os, re, urllib.request, urllib.parse, datetime, hashlib

ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
DATA=os.path.join(ROOT,"data","tools.json")
TODAY=datetime.datetime.now(datetime.timezone.utc)
QUERIES=[
 ("AI Clipper",'("ai video clipper" OR "video clipping" OR "shorts generator")'),
 ("Video AI",'("AI video generator" OR "video repurposing" OR "video editing AI")'),
 ("AI Agents",'("AI agent" OR "agentic workflow")'),
 ("Image AI",'("AI image generator" OR "image editing AI")'),
 ("Audio AI",'("AI audio" OR "voice generator" OR "speech to text")'),
 ("Other AI",'("AI tool" OR "open source AI")'),
]
def get(url, headers=None):
    req=urllib.request.Request(url,headers={"User-Agent":"AIToolHunter/1.0","Accept":"application/json",**(headers or {})})
    with urllib.request.urlopen(req,timeout=25) as r:return json.loads(r.read().decode("utf-8"))
def clean(s): return re.sub(r"\s+"," ",(s or "")).strip()[:260]
def load():
    try:
        with open(DATA,encoding="utf-8") as f:return json.load(f)
    except Exception:return []
def main():
    tools=load(); known={x.get("url","").rstrip("/").lower() for x in tools}
    added=[]
    token=os.getenv("GITHUB_TOKEN")
    gh_headers={"Authorization":"Bearer "+token} if token else {}
    for category,query in QUERIES:
        q=urllib.parse.quote(query+" created:>2025-01-01")
        url=f"https://api.github.com/search/repositories?q={q}&sort=updated&order=desc&per_page=30"
        try:
            result=get(url,gh_headers)
            for repo in result.get("items",[]):
                name=clean(repo.get("name")); desc=clean(repo.get("description"))
                page=repo.get("html_url","").rstrip("/")
                if not page or page.lower() in known:continue
                text=(name+" "+desc+" "+str(repo.get("topics",[]))).lower()
                if not any(k in text for k in ["ai","video","clip","agent","llm","image","audio","speech","generat"]):continue
                created=repo.get("created_at") or TODAY.isoformat()
                item={"id":"gh-"+hashlib.sha1(page.encode()).hexdigest()[:12],"name":name,
                      "url":page,"description":desc or "Public GitHub project; inspect its README for capabilities.",
                      "category":category,"pricing":"free" if repo.get("license") else "unknown",
                      "device":"web","source":"GitHub","discovered":TODAY.strftime("%Y-%m-%d"),
                      "created_at":created,"stars":repo.get("stargazers_count",0)}
                tools.append(item);known.add(page.lower());added.append(item)
        except Exception as e: print("GitHub scan issue:",category,str(e)[:180])
    # Hugging Face Spaces: public search API. Candidate status only; not a quality endorsement.
    hf_terms=["video clipper","AI video","AI agent","image generator","text to speech"]
    for term in hf_terms:
        try:
            url="https://huggingface.co/api/spaces?search="+urllib.parse.quote(term)+"&sort=lastModified&direction=-1&limit=20"
            rows=get(url)
            for row in rows:
                sid=row.get("id","")
                if not sid:continue
                page="https://huggingface.co/spaces/"+sid
                if page.lower() in known:continue
                low=term.lower()
                category="AI Clipper" if "clip" in low else "Video AI" if "video" in low else "AI Agents" if "agent" in low else "Image AI" if "image" in low else "Audio AI"
                tools.append({"id":"hf-"+hashlib.sha1(page.encode()).hexdigest()[:12],
                    "name":sid.split("/")[-1],"url":page,
                    "description":"Hugging Face public demo space matching: "+term+". Test availability and outputs before relying on it.",
                    "category":category,"pricing":"unknown","device":"web","source":"Hugging Face",
                    "discovered":TODAY.strftime("%Y-%m-%d"),"created_at":row.get("createdAt") or TODAY.isoformat()})
                known.add(page.lower());added.append(tools[-1])
        except Exception as e: print("Hugging Face scan issue:",term,str(e)[:180])
    # newest first; preserve seeded entries and cap directory growth
    tools.sort(key=lambda x:x.get("created_at",""),reverse=True)
    with open(DATA,"w",encoding="utf-8") as f:json.dump(tools[:1000],f,ensure_ascii=False,indent=2)
    print(f"Discovery complete: {len(added)} new candidates; {min(len(tools),1000)} total entries.")
if __name__=="__main__":main()
