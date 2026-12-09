import tomllib
import unittest
from pathlib import Path

from tools import build

ROOT = Path(__file__).resolve().parent.parent


class Catalog(unittest.TestCase):
    def setUp(self):
        self.c = build.load_all()

    def test_catalog_has_no_errors(self):
        self.assertEqual(build.check_all(self.c), [])

    def test_generated_pages_are_current(self):
        for path, text in build.generated_pages(self.c).items():
            self.assertTrue(path.exists(), f"{path} missing; run python tools/build.py tables")
            self.assertEqual(path.read_text(), text.rstrip("\n") + "\n", f"{path.name} is stale")

    def test_traditional_chinese_pages_are_current(self):
        for path, text in build.derived_pages(self.c).items():
            self.assertTrue(path.exists(), f"{path} missing; run python tools/build.py tables")
            self.assertEqual(path.read_text(), text.rstrip("\n") + "\n", f"{path.name} is stale")

    def test_injected_blocks_are_current(self):
        self.assertTrue(build.apply_injections(self.c, only_check=True),
                        "a generated block is stale; run python tools/build.py tables")

    def test_bad_entries_are_caught(self):
        p = self.c["projects"][0]
        bad = [dict(p, evidence="L9", repro="maybe", layer="nowhere", orders="maybe")]
        errs = build.check(self.c["papers"], bad, self.c["layers"])
        for needle in ("unknown evidence", "unknown repro", "unknown layer", "orders must be one of"):
            self.assertTrue(any(needle in e for e in errs), needle)

    def test_changelog_rules(self):
        ok = {"date": "2026-12-01", "pr": 1, "summary": "x.", "summary_zh": "x。"}
        self.assertEqual(build.check_changelog([ok]), [])
        errs = build.check_changelog([dict(ok, pr=2, date="2026-12-02"), dict(ok, repos=0)])
        self.assertTrue(any("date order" in e for e in errs))
        self.assertTrue(any("positive whole number" in e for e in errs))
        self.assertTrue(any("one entry per pull request" in e for e in build.check_changelog([ok, ok])))
        self.assertTrue(any("bad date" in e for e in build.check_changelog([dict(ok, date="2026-02-30")])))
        self.assertTrue(any("positive whole number" in e for e in build.check_changelog([dict(ok, repos=True)])))
        self.assertTrue(build.check_changelog([]))

    def test_hosted_service_rules(self):
        ok = {"id": "x", "name": "X MCP", "provider": "X", "url": "https://x.example/docs", "layers": ["data", "execution"],
              "orders": "live", "checked": "2026-12-09", "reads": "r", "reads_zh": "读", "order_path": "o",
              "order_path_zh": "下单", "brief": "b", "brief_zh": "简", "limit": "l", "limit_zh": "限", "sources": [
                  {"what": "data", "url": "https://x.example/docs"}, {"what": "orders", "url": "https://x.example/docs"},
                  {"what": "limit", "url": "https://x.example/docs"}]}
        layers = {"data", "execution"}
        self.assertEqual(build.check_hosted([ok], layers), [])
        self.assertTrue(any("orders source" in e for e in build.check_hosted(
            [dict(ok, sources=[{"what": "data", "url": "https://x.example/docs"}])], layers)))
        self.assertTrue(any("unknown layer" in e for e in build.check_hosted([dict(ok, layers=["nope"])], layers)))
        self.assertTrue(any("missing limit_zh" in e for e in build.check_hosted([dict(ok, limit_zh="")], layers)))
        self.assertTrue(any("missing brief_zh" in e for e in build.check_hosted([dict(ok, brief_zh="")], layers)))
        self.assertTrue(any("duplicate" in e for e in build.check_hosted([ok, ok], layers)))
        self.assertTrue(any("url must be https" in e for e in build.check_hosted([dict(ok, url="http://x.example")], layers)))
        bad_src = [dict(s, url="http://x.example") if s["what"] == "data" else s for s in ok["sources"]]
        self.assertTrue(any("source url must be https" in e for e in build.check_hosted([dict(ok, sources=bad_src)], layers)))
        self.assertTrue(any("limit source" in e for e in build.check_hosted(
            [dict(ok, sources=[s for s in ok["sources"] if s["what"] != "limit"])], layers)))
        self.assertTrue(any("must be a list" in e for e in build.check_hosted([dict(ok, layers="data")], layers)))
        data_only = {k: v for k, v in ok.items() if k not in ("order_path", "order_path_zh")}
        data_only.update(orders="none", layers=["data"], sources=[s for s in ok["sources"] if s["what"] != "orders"])
        self.assertEqual(build.check_hosted([data_only], layers), [])
        self.assertTrue(any("missing order_path_zh" in e for e in build.check_hosted([dict(ok, order_path_zh="")], layers)))
        self.assertTrue(any("only for services that place orders" in e
                            for e in build.check_hosted([dict(data_only, order_path="o")], layers)))

    def test_hosted_services_show_once_on_home_pages_and_on_each_layer_page(self):
        pages = [(ROOT / n).read_text() for n in ("README.md", "README.zh-CN.md", "README.zh-TW.md")]
        for h in self.c["hosted"]:
            for page in pages:
                self.assertEqual(page.count(f"- [{h['name']}]({h['url']})"), 1)
            for lay in h["layers"]:
                self.assertIn(f"[{h['name']}]({h['url']}) 🏢", (ROOT / "layers" / f"{lay}.md").read_text())

    def test_hosted_services_sit_under_their_home_layer_heading(self):
        text = (ROOT / "README.md").read_text()
        for h in self.c["hosted"]:
            title = build.HOSTED_README_TITLES[build.hosted_home(h)][0]
            line = text.index(f"- [{h['name']}]({h['url']})")
            self.assertEqual(text.rfind("#### ", 0, line), text.index(f"#### {title}"))

    def test_home_page_has_no_whats_new(self):
        for name in ("README.md", "README.zh-CN.md", "README.zh-TW.md"):
            text = (ROOT / name).read_text()
            self.assertNotIn("gen:whatsnew", text)
            self.assertNotIn("gen:updated", text)

    def test_markdown_inside_html_blocks_is_caught(self):
        bad = ("<!-- gen:x -->**Bold** and [a link](#x)<!-- /gen:x -->\n\n"
               "<p align=\"center\">\n**also raw**\n</p>\n")
        self.assertEqual([n for n, _ in build.markdown_in_html(bad)], [1, 4])
        good = ("<!-- gen:x -->\n**Bold** and [a link](#x)\n<!-- /gen:x -->\n\n"
                "> <sub><!-- gen:y -->87<!-- /gen:y --> · <a href=\"#x\">x</a></sub>\n\n"
                "```\n<p>**not checked in code**</p>\n```\n"
                "<!--\n**hidden in a comment**\n-->\n")
        self.assertEqual(build.markdown_in_html(good), [])

    def test_no_page_prints_raw_markdown(self):
        self.assertEqual(build.check_rendering([p for p in build.markdown_pages() if p.exists()]), [])

    def test_timeline_needs_a_review_date(self):
        self.assertTrue(any("reviewed" in e for e in build.check_all(dict(self.c, timeline_reviewed=""))))

    def entry(self, **kw):
        p = next(p for p in self.c["projects"] if p["id"] == "alpaca-mcp-server")
        return dict(p, **kw)

    def errs(self, *projects):
        return build.check(self.c["papers"], list(projects), self.c["layers"])

    def test_order_authority_needs_pinned_evidence(self):
        self.assertTrue(any("needs a pinned 'orders' source" in e for e in self.errs(self.entry(sources=[]))))
        moved = [dict(s, url=s["url"].replace(self.entry()["last_sha"], "f" * 40)) for s in self.entry()["sources"]]
        self.assertTrue(any("not pinned to last_sha" in e for e in self.errs(self.entry(sources=moved))))
        self.assertTrue(any("orders must be one of" in e for e in self.errs(self.entry(orders=None))))

    def test_commit_must_be_a_full_hash(self):
        self.assertTrue(any("full 40-character" in e for e in self.errs(self.entry(last_sha="d8dac43"))))

    def test_license_status_rules(self):
        self.assertTrue(any("needs the license_file" in e for e in self.errs(self.entry(license_file=""))))
        self.assertTrue(any("declared-only license needs" in e
                            for e in self.errs(self.entry(license_status="declared"))))
        self.assertTrue(any("unknown license_status" in e for e in self.errs(self.entry(license_status="maybe"))))

    def test_declared_maintenance_needs_a_source(self):
        self.assertTrue(any("needs a pinned 'maintenance' source" in e
                            for e in self.errs(self.entry(maintenance="unmaintained"))))

    def test_headline_license_groups_add_up(self):
        listed = build.listed(self.c["projects"])
        self.assertEqual(sum(build.license_groups(self.c["projects"])), len(listed))
        self.assertIn(f"{len(listed)} repositories (", build.headline(self.c))

    def test_live_and_paper_marks_link_to_evidence(self):
        for p in build.listed(self.c["projects"]):
            line = build.readme_entry(p, zh=False)
            if p["orders"] in ("live", "paper"):
                self.assertIn(f"]({build.source(p, 'orders')})", line, p["id"])
        # the commit each entry was checked at is on its layer page
        pages = {lay["id"]: build.render_layer_page(self.c, lay) for lay in self.c["layers"]}
        for p in build.listed(self.c["projects"]):
            self.assertIn(build.tree_url(p), pages[p["layer"]], p["id"])

    def test_every_category_is_in_one_home_page_group(self):
        self.assertEqual(build.check_groups(self.c["layers"]), [])
        lay = dict(self.c["layers"][0])
        lay["group"] = [dict(g, categories=[]) for g in lay["group"]]
        self.assertTrue(any("exactly one home-page group" in e for e in build.check_groups([lay])))
        lay["group"] = lay["group"] + [{"title": "x", "title_zh": "x", "categories": ["agent-multi"]}]
        self.assertTrue(any("not a category of this layer" in e for e in build.check_groups([lay])))

    def test_home_page_shows_a_few_picks_and_every_layer_page_shows_everything(self):
        en = (ROOT / "README.md").read_text()
        zh = (ROOT / "README.zh-CN.md").read_text()
        for lay in self.c["layers"]:
            page = (ROOT / "layers" / f"{lay['id']}.md").read_text()
            for g in lay["group"]:
                picks, more = build.readme_picks(self.c, g)
                self.assertLessEqual(len(picks), build.README_PICKS)
                total = sum(1 for p in build.listed(self.c["projects"]) if p["category"] in g["categories"])
                self.assertEqual(len(picks) + more, total)
                for p in picks:
                    self.assertIn(f"- [{p['name']}]({build.gh(p)})", en)
                if more:
                    self.assertIn(f"- [{more} more →](layers/{lay['id']}.md", en)
                    self.assertIn(f"- [另有 {more} 个 →](layers/{lay['id']}.md", zh)
            for p in build.listed(self.c["projects"]):
                if p["layer"] == lay["id"]:
                    self.assertIn(f"[{build.esc(p['name'])}]({build.gh(p)})", page, p["id"])

    def test_home_page_marks(self):
        p = self.entry(orders="none", license_status="restricted", license_file="LICENSE", maintenance=None,
                       checked="2026-12-09", last_commit="2026-12-01", read="readme")
        self.assertEqual(build.readme_marks(p), f"[❓]({build.license_url(p)})")
        slowing = dict(p, license_status="open", last_commit="2026-06-01")
        self.assertEqual(build.readme_marks(slowing), "")
        dormant = dict(slowing, last_commit="2025-01-01")
        self.assertEqual(build.readme_marks(dormant), "⚪")
        quiet = dict(slowing, maintenance="unmaintained",
                     sources=[{"what": "maintenance", "url": "https://github.com/o/r/blob/x/README.md#L1"}])
        self.assertEqual(build.readme_marks(quiet), "[⚪](https://github.com/o/r/blob/x/README.md#L1)")

    def test_home_page_has_no_stars_badge_or_logo(self):
        for name in ("README.md", "README.zh-CN.md", "README.zh-TW.md"):
            text = (ROOT / name).read_text()
            self.assertNotIn("/stargazers", text, name)
            self.assertNotIn("assets/logo", text, name)

    def test_category_must_belong_to_layer(self):
        p = next(p for p in self.c["projects"] if p.get("layer") == "data")
        errs = build.check(self.c["papers"], [dict(p, category="agent-multi")], self.c["layers"])
        self.assertTrue(any("is not in layer" in e for e in errs))

    def test_duplicate_repository_is_caught(self):
        p = next(p for p in self.c["projects"] if p.get("layer"))
        errs = build.check(self.c["papers"], [p, dict(p, id=p["id"] + "-copy", repo=p["repo"].upper())], self.c["layers"])
        self.assertTrue(any("already catalogued" in e for e in errs))

    def test_a_repository_may_appear_twice_only_on_different_branches(self):
        p = next(p for p in self.c["projects"] if p.get("layer") and not p.get("branch"))
        twin = dict(p, id=p["id"] + "-old", branch="0.7.x")
        errs = build.check(self.c["papers"], [p, twin], self.c["layers"])
        self.assertFalse(any("already catalogued" in e for e in errs))
        self.assertEqual(build.gh(twin), f"https://github.com/{p['repo']}/tree/0.7.x")
        errs = build.check(self.c["papers"], [twin, dict(twin, id=twin["id"] + "2")], self.c["layers"])
        self.assertTrue(any("already catalogued" in e for e in errs))

    def test_private_links_are_refused(self):
        c = dict(self.c, articles=[{"title": "t", "author": "a", "url": "https://x." + "slack.com/archives/1", "source": "blog",
                                    "date": "2026-01-01", "layer": "data", "why": "w", "checked": "2026-01-01"}])
        self.assertTrue(any("private workspace" in e for e in build.check_all(c)))

    def test_every_teardown_listed_in_catalog(self):
        ids = {p["id"] for p in self.c["projects"] if p["read"] == "teardown"}
        files = {f.stem for f in (ROOT / "docs" / "teardowns").glob("*.md")}
        self.assertEqual(ids, files)

    def test_every_layer_has_a_page_and_both_readmes_list_it(self):
        en, zh = (ROOT / "README.md").read_text(), (ROOT / "README.zh-CN.md").read_text()
        for lay in self.c["layers"]:
            self.assertTrue((ROOT / "layers" / f"{lay['id']}.md").exists())
            self.assertIn(f"## {lay['num']}. {lay['title']}:", en)
            self.assertIn(f"## {lay['num']}. {lay['title_zh']}：", zh)

    def test_readmes_list_the_same_repositories(self):
        import re
        pat = re.compile(r"^- \[[^\]]+\]\((https://github\.com/[^)]+)\)", re.M)
        en = pat.findall((ROOT / "README.md").read_text())
        zh = pat.findall((ROOT / "README.zh-CN.md").read_text())
        self.assertEqual(en, zh)

    def test_no_project_reaches_l3(self):
        # docs/02-evidence-ladder.md states that none does; this fails when the claim stops being true.
        self.assertEqual([p["id"] for p in self.c["projects"] if p["evidence"] == "L3"], [])

    def test_exclusions_are_valid_and_disjoint_from_catalog(self):
        with open(ROOT / "catalog" / "excluded.toml", "rb") as f:
            excluded = tomllib.load(f)["excluded"]
        repos = {p["repo"].lower() for p in self.c["projects"]}
        for e in excluded:
            self.assertIn(e["reason"], {"general-list", "quant-library", "token", "referral", "duplicate", "no-code", "upsell", "stale"})
            self.assertNotIn(e["repo"].lower(), repos)


if __name__ == "__main__":
    unittest.main()


class Evidence(unittest.TestCase):
    """What the component matrix and the recipes claim must be cited, and every cited link must be checked."""

    def setUp(self):
        import copy
        self.c = copy.deepcopy(build.load_all())

    def errors(self):
        return build.check_components(self.c)

    def test_component_needs_a_source_for_each_core_fact(self):
        self.c["components"][0]["sources"] = []
        errs = self.errors()
        for what in build.COMPONENT_MUST_CITE:
            self.assertTrue(any(f"no pinned source for {what}" in e for e in errs), what)

    def test_installed_or_run_needs_the_full_record(self):
        m = self.c["components"][0]
        m.update(verification="run", verify_cmd="pip install x", verify_date="2026-11-10")
        errs = self.errors()
        self.assertTrue(any("needs verify_env" in e for e in errs))
        self.assertTrue(any("needs verify_result" in e for e in errs))
        m.update(verify_env="Ubuntu 24.04, Python 3.12", verify_result="imported")
        self.assertEqual(self.errors(), [])

    def test_recipe_marked_run_needs_a_run_record(self):
        r = self.c["recipes"][0]
        r["status"] = "run"
        errs = self.errors()
        for k in build.RUN_PROOF:
            self.assertTrue(any(f"needs run.{k}" in e for e in errs), k)
        r["run"] = {"date": "2026-11-10", "env": "Ubuntu 24.04", "commits": "qlib abc1234", "cmd": "make demo",
                    "result": "one factor evaluated", "log": "https://example.org/log"}
        self.assertEqual(self.errors(), [])
        r["status"] = "design"
        self.assertTrue(any("only for status = run" in e for e in self.errors()))

    def test_recipe_links_must_be_pinned(self):
        self.c["recipes"][0]["links"] = [{"label": "docs", "url": "https://github.com/microsoft/qlib/blob/main/README.md"}]
        self.assertTrue(any("must be pinned" in e for e in self.errors()))

    def test_every_cited_link_is_a_check_target(self):
        links = build.evidence_links(self.c)
        urls = {u for _, _, u in links}
        cited = {s["url"] for p in self.c["projects"] for s in p.get("sources", [])}
        for m in self.c["components"]:
            cited |= {s["url"] for s in m.get("sources", [])} | {g["url"] for g in m.get("integrations", []) if g.get("url")}
        for r in self.c["recipes"]:
            cited |= {x["url"] for x in r.get("links", [])}
        cited |= {s["url"] for h in self.c["hosted"] for s in h.get("sources", [])}
        self.assertEqual(urls, cited)
        self.assertEqual({k for k, _, _ in links}, {"source", "component", "integration", "recipe", "hosted"})


class Wording(unittest.TestCase):
    def test_counts_agree_with_their_noun(self):
        self.assertEqual([build.num(n, "paper") for n in (0, 1, 2)], ["0 papers", "1 paper", "2 papers"])
        self.assertEqual([build.num(n, "repository", "repositories") for n in (0, 1, 2)],
                         ["0 repositories", "1 repository", "2 repositories"])

    def test_no_generated_page_says_one_of_a_plural(self):
        c = build.load_all()
        pages = dict(build.generated_pages(c))
        texts = [t for t in pages.values()] + [(ROOT / "README.md").read_text()]
        for text in texts:
            self.assertNotRegex(text, r"(?<![\d.,])\b1 (papers|repos|repositories|articles|deep dives|components)\b")

    def test_chinese_house_style(self):
        self.assertEqual(build.zh_style("在美股与Polymarket上运行LLM智能体"), "在美股与 Polymarket 上运行 LLM 智能体")
        self.assertEqual(build.zh_style("仅模拟,不下单;见说明(英文)"), "仅模拟，不下单；见说明（英文）")
        self.assertEqual(build.zh_style("见[组件矩阵](docs/components.md)和 `pip install x`"), "见[组件矩阵](docs/components.md)和 `pip install x`")
        ok = "个人交易智能体全栈（CLI、MCP、Web）：投研与回测"
        self.assertEqual(build.zh_style(ok), ok)

    def test_chinese_entries_end_a_sentence_before_the_warning(self):
        self.assertEqual(build.end_zh("抽取正文（标题、日期）"), "抽取正文（标题、日期）。")
        for name in ("README.zh-CN.md", "README.zh-TW.md"):
            for line in (ROOT / name).read_text().splitlines():
                if line.startswith("- [") and "⚠️" in line:
                    self.assertRegex(line, r"[。！？.] ?⚠️", f"{name}: {line[:60]}")
