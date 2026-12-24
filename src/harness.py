"""QA harness core: flaky detection, screenshot diff, report. Pattern: pure functions, testable alone."""
from PIL import Image
import json, pathlib

def flaky_rate(results: list[bool]) -> dict:
    """results: pass=True per run. Flaky = mixed outcomes."""
    if not results: return {"runs":0,"pass_rate":0,"flaky":False}
    p=sum(results)/len(results)
    return {"runs":len(results),"pass_rate":round(p,3),"flaky":0<p<1}

def screenshot_diff(a:str,b:str,threshold:int=10) -> dict:
    ia,ib=Image.open(a).convert("RGB"),Image.open(b).convert("RGB")
    if ia.size!=ib.size: return {"same_size":False,"diff_pct":100.0,"changed":True}
    pa,pb=list(ia.get_flattened_data()),list(ib.get_flattened_data())
    diff=sum(1 for x,y in zip(pa,pb) if sum(abs(x[i]-y[i]) for i in range(3))>threshold)
    pct=round(100*diff/len(pa),3)
    return {"same_size":True,"diff_pct":pct,"changed":pct>0.1}

def ci_report(tests:list[dict],out:str="reports/report.json") -> dict:
    flaky=[t["name"] for t in tests if flaky_rate(t["results"])["flaky"]]
    report={"total":len(tests),"flaky":flaky,
            "stable_pass":[t["name"] for t in tests if all(t["results"])],
            "stable_fail":[t["name"] for t in tests if not any(t["results"])],
            "verdict":"FAIL" if any(not any(t["results"]) for t in tests) else "PASS"}
    pathlib.Path(out).parent.mkdir(parents=True,exist_ok=True)
    pathlib.Path(out).write_text(json.dumps(report,indent=2))
    return report
