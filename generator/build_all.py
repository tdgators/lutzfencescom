"""Regenerate every site (or one) from sites.py + the shared templates.

Run: python3 build_all.py                      # all sites
     python3 build_all.py --site brooksvillefence.com
"""
import argparse
import shutil
import sys
from pathlib import Path

import build_core, build_services, build_towns, build_pdf, build_sitemap
import build_new
from articles import ARTICLES
from data import CURRENT, THEME, use_site
from sites import SITES
from templates import WRITTEN_PAGES, write_legacy_redirects

ASSETS_SRC = Path(__file__).resolve().parent.parent / "assets"  # shared css/js/images (lutzfencescom repo)
MEDIA_SRC = Path(__file__).resolve().parent / "media"  # per-site hero photo/video (Story Hero); each site gets only its own


def sync_site_media(out_dir):
    """Copy this site's hero photo (THEME hero_image under images/) and hero video (THEME hero_video)."""
    for key, dest in (("hero_image", "images"), ("hero_video", "video")):
        name = THEME.get(key)
        if name and (MEDIA_SRC / Path(name).name).exists():
            target = out_dir / "assets" / dest / name
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(MEDIA_SRC / Path(name).name, target)
    for band in THEME.get("bands", []):  # lifestyle photos for the home-page bands
        src = MEDIA_SRC / Path(band[0]).name
        if src.exists():
            target = out_dir / "assets" / "images" / band[0]
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.copy2(src, target)


def sync_shared_files(out_dir, domain):
    """Give a site its own copy of the shared assets, plus the files GitHub Pages needs."""
    if out_dir.resolve() != ASSETS_SRC.parent.resolve():
        for sub in ("css", "js", "images"):
            shutil.copytree(ASSETS_SRC / sub, out_dir / "assets" / sub, dirs_exist_ok=True)
        gitignore = out_dir / ".gitignore"
        if not gitignore.exists():
            gitignore.write_text(".DS_Store\n")
        readme = out_dir / "README.md"
        if not readme.exists():
            readme.write_text(
                f"# {domain}\n\nGenerated site — do not edit these files by hand.\n\n"
                "The pages are built from the shared generator in the `lutzfencescom` repo:\n\n"
                f"```\ncd ../lutzfencescom/generator\npython3 build_all.py --site {domain}\n```\n\n"
                "Site-specific settings and wording live in `generator/sites.py`.\n")
    (out_dir / "CNAME").write_text(domain + "\n")


def build_site(domain):
    use_site(domain)
    WRITTEN_PAGES.clear()
    out_dir = CURRENT["out_dir"]
    out_dir.mkdir(parents=True, exist_ok=True)
    sync_shared_files(out_dir, domain)
    sync_site_media(out_dir)
    build_core.build_home(); build_core.build_about(); build_core.build_service_areas()
    build_core.build_contact(); build_core.build_faq(); build_core.build_gallery()
    build_core.build_pricing(); build_core.build_privacy(); build_core.build_warranty(); build_core.build_hoa_guide(); build_core.build_reviews(); build_core.build_financing(); build_core.build_care(); build_core.build_404()
    build_services.build_materials(); build_services.build_styles()
    build_services.build_commercial(); build_services.build_other_services()
    build_new.build_new_pages()
    build_new.build_articles()
    build_towns.build_towns()
    build_pdf.build_warranty_pdf()
    stubs = write_legacy_redirects(out_dir)  # after every page, so each gets its old .html address
    build_sitemap.build_sitemap()
    print(f"{domain}: built {len(WRITTEN_PAGES)} pages + {stubs} redirect stubs -> {out_dir}")


def core_pages(out_dir):
    """Every page on disk except town pages (fence-company-<town>-fl/) and articles, which are per-site,
    and the <slug>.html redirect stubs (pages are always .../index.html; stubs mirror them, articles included)."""
    articles = {f"{slug}/index.html" for slug in ARTICLES}
    return {str(p.relative_to(out_dir)) for p in out_dir.rglob("*.html")
            if p.relative_to(out_dir).parts[0] not in ("generator", "assets", ".git", ".claude")
            and not p.relative_to(out_dir).parts[0].startswith("fence-company-")
            and str(p.relative_to(out_dir)) not in articles
            and p.name in ("index.html", "404.html")}


def check_core_pages():
    """Fail if any site is missing a core page another site has (towns and articles are meant to differ)."""
    pages = {d: core_pages(cfg["out_dir"]) for d, cfg in SITES.items() if cfg["out_dir"].exists()}
    every = set().union(*pages.values())
    gaps = {d: sorted(every - have) for d, have in pages.items() if every - have}
    for d, missing in gaps.items():
        print(f"CORE PAGE CHECK: {d} is missing {len(missing)}: {', '.join(missing)}")
    if gaps:
        sys.exit("core pages differ between sites; build those sites, or delete stale pages")
    print(f"core page check: all {len(pages)} sites have the same {len(every)} core pages")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    parser.add_argument("--site", choices=sorted(SITES), help="build only this site")
    args = parser.parse_args()
    for domain in ([args.site] if args.site else SITES):
        build_site(domain)
    check_core_pages()
