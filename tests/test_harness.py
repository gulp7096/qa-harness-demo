import sys; sys.path.insert(0,"src")
from harness import flaky_rate, screenshot_diff, ci_report
from PIL import Image
import tempfile, os
from playwright.sync_api import sync_playwright

def test_flaky():
    assert flaky_rate([True,False,True])["flaky"]
    assert not flaky_rate([True,True])["flaky"]
    assert flaky_rate([])["runs"]==0

def test_diff():
    d=tempfile.mkdtemp()
    Image.new("RGB",(10,10),"white").save(f"{d}/a.png")
    Image.new("RGB",(10,10),"black").save(f"{d}/b.png")
    assert screenshot_diff(f"{d}/a.png",f"{d}/a.png")["diff_pct"]==0
    assert screenshot_diff(f"{d}/a.png",f"{d}/b.png")["changed"]

def test_report(tmp_path):
    r=ci_report([{"name":"login","results":[True,True]},
                 {"name":"cart","results":[True,False]}],
                str(tmp_path/"r.json"))
    assert r["flaky"]==["cart"] and r["verdict"]=="PASS"

def test_public_demo_site():
    """Login flow + screenshot. DEMO_URL env points at Sauce Demo in CI;
    local fixture default keeps the test hermetic offline."""
    import os, pathlib
    url=os.environ.get("DEMO_URL",pathlib.Path("demo_site.html").resolve().as_uri())
    with sync_playwright() as p:
        b=p.chromium.launch(); page=b.new_page()
        page.goto(url,timeout=30000)
        page.fill("#user-name","standard_user")
        page.fill("#password","secret_sauce")
        page.click("#login-button")
        page.wait_for_selector(".inventory_list",timeout=15000)
        assert page.locator(".inventory_item").count()==6
        page.screenshot(path="reports/inventory.png")
        b.close()
