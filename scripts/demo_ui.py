"""
Rekam demo UI KerjoLe pakai Playwright (chromium).

Prasyarat (dua terminal):
  cd Backend && DATABASE_URL=sqlite:////tmp/kerjole_demo.db python3 -m uvicorn app.main:app --port 8010
  cd Frontend && VITE_API_URL=http://127.0.0.1:8010 npm run dev

Jalankan:
  python3 scripts/demo_ui.py --out demo-output
"""

import argparse
import asyncio
import re
import sys
from pathlib import Path

from playwright.async_api import async_playwright

BASE = "http://localhost:5173"

ACCOUNTS = {
    "pelamar": ("user@kerjole.com", "user12345"),
    "perusahaan": ("company@kerjole.com", "company12345"),
    "admin": ("admin@kerjole.com", "admin12345"),
}

MINIMAL_PDF = (
    b"%PDF-1.4\n"
    b"1 0 obj<</Type/Catalog/Pages 2 0 R>>endobj\n"
    b"2 0 obj<</Type/Pages/Kids[3 0 R]/Count 1>>endobj\n"
    b"3 0 obj<</Type/Page/Parent 2 0 R/MediaBox[0 0 612 792]/Contents 4 0 R>>endobj\n"
    b"4 0 obj<</Length 60>>stream\n"
    b"BT /F1 24 Tf 72 700 Td (CV Demo KerjoLe) Tj ET\n"
    b"endstream endobj\n"
    b"trailer<</Root 1 0 R>>\n"
)

steps = []
problems = []


async def shot(page, out: Path, name: str):
    await page.wait_for_timeout(700)
    await page.screenshot(path=str(out / f"{name}.png"))
    steps.append(name)
    print(f"  [shot] {name}")


async def step(name, fn):
    try:
        await fn()
        print(f"[OK] {name}")
    except Exception as exc:
        problems.append(f"{name}: {type(exc).__name__}: {str(exc)[:200]}")
        print(f"[FAIL] {name}: {type(exc).__name__}: {str(exc)[:200]}")


async def login(page, role: str):
    email, password = ACCOUNTS[role]
    await page.goto(f"{BASE}/login", wait_until="networkidle")
    await page.locator("input[type=email]").fill(email)
    await page.locator("input[type=password]").fill(password)
    await page.get_by_role("button", name="Login", exact=True).click()
    await page.wait_for_timeout(1500)
    await page.wait_for_load_state("networkidle")


async def logout(page):
    try:
        await page.get_by_role("button", name="Logout").click()
        await page.wait_for_timeout(1200)
    except Exception:
        await page.goto(f"{BASE}/login", wait_until="networkidle")


async def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--out", default="demo-output")
    parser.add_argument("--headed", action="store_true")
    args = parser.parse_args()

    out = Path(args.out)
    out.mkdir(parents=True, exist_ok=True)
    video_dir = out / "video"
    video_dir.mkdir(exist_ok=True)

    async with async_playwright() as p:
        browser = await p.chromium.launch(headless=not args.headed)
        context = await browser.new_context(
            viewport={"width": 1440, "height": 900},
            record_video_dir=str(video_dir),
            record_video_size={"width": 1440, "height": 900},
        )
        page = await context.new_page()

        console_errors = []
        page.on("console", lambda m: console_errors.append(f"{m.type}: {m.text}") if m.type == "error" else None)
        page.on("pageerror", lambda e: console_errors.append(f"pageerror: {e}"))

        # 1. Landing
        await step("landing", lambda: _landing(page, out))
        # 2. Daftar lowongan
        await step("lowongan", lambda: _lowongan(page, out))
        # 3. Detail lowongan
        await step("detail-lowongan", lambda: _detail_lowongan(page, out))

        # 4. Login pelamar
        await step("login-pelamar", lambda: _login_pelamar(page, out))
        # 5. Dashboard pelamar: tab-tab
        await step("dashboard-overview", lambda: _tab(page, out, "Overview Lamaran", "02-dashboard-overview"))
        await step("dashboard-skill", lambda: _tab(page, out, "Kelola Hard Skill", "03-dashboard-skill"))
        await step("dashboard-project", lambda: _tab(page, out, "Kelola Project", "04-dashboard-project"))
        await step("dashboard-sertifikat", lambda: _tab(page, out, "Kelola Sertifikat", "05-dashboard-sertifikat"))
        await step("dashboard-cv", lambda: _tab(page, out, "Kelola CV", "06-dashboard-cv-tab"))
        # 6. Upload CV (GraphQL multipart)
        await step("upload-cv", lambda: _upload_cv(page, out))
        # 7. Apply job
        await step("apply-job", lambda: _apply_job(page, out))

        # 8. Perusahaan
        await step("logout-pelamar", lambda: logout(page))
        await step("login-perusahaan", lambda: _login_perusahaan(page, out))
        await step("perusahaan-dashboard", lambda: _perusahaan_dashboard(page, out))
        await step("perusahaan-tambah-lowongan", lambda: _tambah_lowongan(page, out))
        await step("perusahaan-kelola-lowongan", lambda: _kelola_lowongan(page, out))
        await step("perusahaan-daftar-pelamar", lambda: _daftar_pelamar(page, out))
        await step("perusahaan-detail-pelamar", lambda: _detail_pelamar(page, out))

        # 9. Admin
        await step("logout-perusahaan", lambda: logout(page))
        await step("login-admin", lambda: _login_admin(page, out))
        await step("admin-pending", lambda: _admin_pending(page, out))
        await step("admin-users", lambda: _admin_users(page, out))

        await page.wait_for_timeout(1200)
        await context.close()
        await browser.close()

    print("\n=== RINGKASAN ===")
    print(f"screenshot: {len(steps)} -> {out}")
    print(f"masalah UI: {len(problems)}")
    for pr in problems:
        print(" -", pr)
    if console_errors:
        print(f"console error: {len(console_errors)}")
        for ce in console_errors[:15]:
            print(" -", ce[:160])
    return 1 if problems else 0


async def _landing(page, out):
    await page.goto(BASE, wait_until="networkidle")
    await shot(page, out, "01-landing")


async def _lowongan(page, out):
    await page.goto(f"{BASE}/lowongan", wait_until="networkidle")
    await shot(page, out, "01b-daftar-lowongan")


async def _detail_lowongan(page, out):
    await page.goto(f"{BASE}/lowongan/1", wait_until="networkidle")
    await shot(page, out, "01c-detail-lowongan")


async def _login_pelamar(page, out):
    await login(page, "pelamar")
    await shot(page, out, "01d-login-pelamar")


async def _login_perusahaan(page, out):
    await login(page, "perusahaan")
    await shot(page, out, "07-login-perusahaan")


async def _login_admin(page, out):
    await login(page, "admin")
    await shot(page, out, "10-login-admin")


async def _tab(page, out, label, name):
    await page.goto(f"{BASE}/pelamar/dashboard", wait_until="networkidle")
    await page.get_by_role("tab", name=label).click()
    await page.wait_for_timeout(900)
    await shot(page, out, name)


async def _upload_cv(page, out):
    await page.goto(f"{BASE}/pelamar/dashboard", wait_until="networkidle")
    await page.get_by_role("tab", name="Kelola CV").click()
    await page.wait_for_timeout(700)
    pdf = out / "cv-demo.pdf"
    pdf.write_bytes(MINIMAL_PDF)
    await page.locator('input[type="file"]').set_input_files(str(pdf))
    await page.wait_for_timeout(500)
    upload = page.get_by_role("button", name=re.compile("upload cv|update cv", re.I))
    if await upload.count():
        await upload.first.click()
    else:
        await page.get_by_role("button", name=re.compile("cv", re.I)).first.click()
    await page.wait_for_timeout(2500)
    await shot(page, out, "06b-upload-cv-hasil")


async def _apply_job(page, out):
    await page.goto(f"{BASE}/lowongan/1", wait_until="networkidle")
    btn = page.get_by_role("button", name=re.compile("lamar", re.I))
    if await btn.count():
        await btn.first.click()
        await page.wait_for_timeout(2000)
    await shot(page, out, "08-lamar-lowongan")


async def _perusahaan_dashboard(page, out):
    await page.goto(f"{BASE}/perusahaan/dashboard", wait_until="networkidle")
    await shot(page, out, "09-perusahaan-dashboard")


async def _tambah_lowongan(page, out):
    await page.goto(f"{BASE}/perusahaan/tambah-lowongan", wait_until="networkidle")
    await shot(page, out, "09b-tambah-lowongan")


async def _kelola_lowongan(page, out):
    await page.goto(f"{BASE}/perusahaan/kelola-lowongan", wait_until="networkidle")
    await shot(page, out, "09c-kelola-lowongan")


async def _daftar_pelamar(page, out):
    await page.goto(f"{BASE}/perusahaan/kelola-lowongan", wait_until="networkidle")
    link = page.get_by_role("link", name=re.compile("lihat pelamar|kandidat|detail", re.I))
    if await link.count():
        await link.first.click()
        await page.wait_for_timeout(1800)
    else:
        await page.goto(f"{BASE}/perusahaan/lowongan/1/pelamar", wait_until="networkidle")
    await shot(page, out, "09d-daftar-pelamar")


async def _detail_pelamar(page, out):
    await page.goto(f"{BASE}/perusahaan/lowongan/1/pelamar", wait_until="networkidle")
    row = page.get_by_role("link", name=re.compile("lihat|buka|detail", re.I))
    if await row.count():
        await row.first.click()
        await page.wait_for_timeout(1800)
    else:
        await page.goto(f"{BASE}/perusahaan/pelamar/1", wait_until="networkidle")
    await shot(page, out, "09e-detail-pelamar")


async def _admin_pending(page, out):
    await page.goto(f"{BASE}/admin", wait_until="networkidle")
    await shot(page, out, "11-admin-dashboard")


async def _admin_users(page, out):
    await page.goto(f"{BASE}/admin", wait_until="networkidle")
    tab = page.get_by_role("tab", name=re.compile("pengguna|user", re.I))
    if await tab.count():
        await tab.first.click()
        await page.wait_for_timeout(1000)
    await shot(page, out, "12-admin-pengguna")


if __name__ == "__main__":
    sys.exit(asyncio.run(main()))
