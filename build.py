import argparse
from datetime import date
import html as html_lib
import json
import os

SITE_DIR = os.path.dirname(os.path.abspath(__file__))
DATA_DIR = os.path.join(SITE_DIR, "data")
OUT_HTML = os.path.join(SITE_DIR, "index.html")
OUT_ROBOTS = os.path.join(SITE_DIR, "robots.txt")
OUT_SITEMAP = os.path.join(SITE_DIR, "sitemap.xml")

CATEGORIES = [
    {"id": "money", "name": "المال والاقتصاد", "icon": "💸"},
    {"id": "love", "name": "الحب والزواج", "icon": "💔"},
    {"id": "work", "name": "العمل والمدير", "icon": "💼"},
    {"id": "tech", "name": "التقنية والموبايل", "icon": "📱"},
    {"id": "health", "name": "الصحة والدايت", "icon": "🥗"},
    {"id": "social", "name": "السوشيال ميديا", "icon": "📲"},
    {"id": "study", "name": "الدراسة والامتحانات", "icon": "📚"},
    {"id": "food", "name": "الأكل والمطبخ", "icon": "🍳"},
    {"id": "friends", "name": "العلاقات والأصدقاء", "icon": "🤝"},
    {"id": "wisdom", "name": "الحكمة والفلسفة", "icon": "🦉"},
]

def load_tips():
    all_tips = []
    tip_id = 1
    for cat in CATEGORIES:
        path = os.path.join(DATA_DIR, f"{cat['id']}.json")
        with open(path, "r", encoding="utf-8") as f:
            items = json.load(f)
        for text in items:
            # Deterministic playful "disaster rating" from 1 to 5
            risk = ((tip_id * 7 + len(text)) % 5) + 1
            all_tips.append({
                "id": tip_id,
                "cat": cat["id"],
                "text": text.strip(),
                "risk": risk
            })
            tip_id += 1
    return all_tips

HTML_TEMPLATE = r'''<!DOCTYPE html>
<html lang="ar" dir="rtl" data-theme="light">
<head>
  <meta charset="UTF-8" />
  <meta name="viewport" content="width=device-width, initial-scale=1.0" />
  <title>نصائح كافلجين للحمقى والمغفلين | 1000 نصيحة مضحكة</title>
  <meta name="description" content="موسوعة نصائح كافلجين للحمقى والمغفلين — 1000 نصيحة عربية ساخرة ومضحكة في المال، الحب، العمل، التقنية، الدايت، السوشيال ميديا، الدراسة، الأكل، الصداقة، والحكمة." />
  <meta name="keywords" content="نصائح كافلجين, نصائح مضحكة, نصائح ساخرة, نكت عربية, حكم مضحكة, 1000 نصيحة, نصائح للحمقى والمغفلين" />
  <meta name="robots" content="index, follow, max-snippet:-1, max-image-preview:large" />
  <meta name="author" content="كافلجين" />
  <meta property="og:title" content="نصائح كافلجين للحمقى والمغفلين | 1000 نصيحة مضحكة" />
  <meta property="og:description" content="1000 نصيحة مضحكة وساخرة لاتخاذ أسوأ قرارات حياتك بثقة تامة وابتسامة عريضة." />
  <meta property="og:type" content="website" />
  <meta property="og:locale" content="ar_AR" />
  <meta property="og:site_name" content="نصائح كافلجين للحمقى والمغفلين" />
  <meta name="twitter:card" content="summary" />
  <meta name="twitter:title" content="نصائح كافلجين للحمقى والمغفلين | 1000 نصيحة مضحكة" />
  <meta name="twitter:description" content="1000 نصيحة عربية ساخرة ومضحكة في 10 تصنيفات يومية." />
  <meta name="theme-color" content="#FAF4E8" />
__SEO_HEAD_EXTRA__
  <link rel="icon" type="image/svg+xml" href="data:image/svg+xml,%3Csvg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 64 64'%3E%3Ccircle cx='32' cy='32' r='30' fill='%23BD3621'/%3E%3Ccircle cx='32' cy='32' r='24' fill='none' stroke='%23FAF4E8' stroke-width='2' stroke-dasharray='4 3'/%3E%3Ctext x='32' y='43' font-family='serif' font-size='32' font-weight='bold' fill='%23FAF4E8' text-anchor='middle'%3E%D9%83%3C/text%3E%3C/svg%3E" />
  <link rel="preconnect" href="https://fonts.googleapis.com" />
  <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
  <link href="https://fonts.googleapis.com/css2?family=Amiri:wght@400;700&family=Cairo:wght@400;500;600;700;800&display=swap" rel="stylesheet" />
  <style>
    :root {
      --bg: #FAF4E8;
      --bg-dot: rgba(30, 24, 20, 0.045);
      --surface: #FFFDF8;
      --surface-alt: #F3EBDC;
      --ink: #1E1814;
      --ink-soft: #5C4F44;
      --ink-muted: #7F7062;
      --border: #DFD2BD;
      --border-strong: #C4B297;
      --accent: #BD3621;
      --accent-hover: #9C2917;
      --accent-soft: #F9E5E1;
      --gold: #B9770E;
      --gold-soft: #FBF0DA;
      --success: #246A49;
      --shadow-sm: 0 2px 6px rgba(30, 24, 20, 0.05);
      --shadow-card: 0 10px 30px rgba(30, 24, 20, 0.07);
      --shadow-offset: 6px 6px 0px #E6DAC5;
      --radius: 14px;
      --radius-sm: 9px;
      --font-display: 'Amiri', 'Traditional Arabic', Georgia, serif;
      --font-sans: 'Cairo', 'Tajawal', 'Segoe UI', Tahoma, Arial, sans-serif;
      color-scheme: light;
    }

    html[data-theme="dark"] {
      color-scheme: dark;
      --bg: #171310;
      --bg-dot: rgba(244, 236, 224, 0.04);
      --surface: #221D19;
      --surface-alt: #2B241F;
      --ink: #F4ECE0;
      --ink-soft: #CEC2B3;
      --ink-muted: #9B8D7E;
      --border: #3B322A;
      --border-strong: #53463B;
      --accent: #E55A40;
      --accent-hover: #F06D54;
      --accent-soft: rgba(229, 90, 64, 0.16);
      --gold: #E0A33A;
      --gold-soft: rgba(224, 163, 58, 0.15);
      --success: #45A375;
      --shadow-sm: 0 2px 8px rgba(0, 0, 0, 0.28);
      --shadow-card: 0 14px 36px rgba(0, 0, 0, 0.42);
      --shadow-offset: 6px 6px 0px #2F2721;
    }

    *, *::before, *::after {
      box-sizing: border-box;
      margin: 0;
      padding: 0;
    }

    html {
      scroll-behavior: smooth;
    }

    body {
      font-family: var(--font-sans);
      background-color: var(--bg);
      background-image: radial-gradient(var(--bg-dot) 1px, transparent 1px);
      background-size: 20px 20px;
      color: var(--ink);
      line-height: 1.65;
      min-height: 100vh;
      transition: background-color 0.25s ease, color 0.25s ease;
    }

    button, input, select, textarea {
      font-family: inherit;
      font-size: inherit;
      color: inherit;
    }

    a {
      color: inherit;
      text-decoration: none;
    }

    .container {
      width: 100%;
      max-width: 1140px;
      margin: 0 auto;
      padding: 0 20px;
    }

    /* Editorial Masthead */
    .masthead {
      padding: 20px 0 16px;
      border-bottom: 2px solid var(--ink);
      position: relative;
    }

    .masthead::after {
      content: "";
      display: block;
      height: 1px;
      background: var(--border-strong);
      margin-top: 4px;
      position: absolute;
      left: 0;
      right: 0;
      bottom: -6px;
    }

    .masthead-top {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
      padding-bottom: 14px;
      border-bottom: 1px solid var(--border);
      font-size: 0.84rem;
      color: var(--ink-muted);
      flex-wrap: wrap;
    }

    .edition-meta {
      display: flex;
      align-items: center;
      gap: 10px;
      font-weight: 600;
    }

    .edition-dot {
      color: var(--accent);
    }

    .top-actions {
      display: flex;
      align-items: center;
      gap: 8px;
    }

    .icon-btn {
      display: inline-flex;
      align-items: center;
      justify-content: center;
      gap: 6px;
      padding: 6px 12px;
      border-radius: 999px;
      border: 1px solid var(--border-strong);
      background: var(--surface);
      color: var(--ink);
      font-size: 0.84rem;
      font-weight: 600;
      cursor: pointer;
      transition: all 0.18s ease;
      white-space: nowrap;
    }

    .icon-btn:hover {
      border-color: var(--accent);
      color: var(--accent);
      transform: translateY(-1px);
    }

    .masthead-main {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 24px;
      padding: 24px 0 12px;
    }

    .brand-copy {
      flex: 1;
      min-width: 0;
    }

    h1.site-title {
      font-family: var(--font-display);
      font-size: clamp(2.1rem, 4.6vw, 3.45rem);
      font-weight: 700;
      line-height: 1.2;
      color: var(--ink);
      letter-spacing: -0.01em;
    }

    .site-subtitle {
      margin-top: 8px;
      font-size: clamp(0.95rem, 1.5vw, 1.08rem);
      color: var(--ink-soft);
      max-width: 650px;
    }

    .official-seal {
      flex-shrink: 0;
      width: 96px;
      height: 96px;
      border-radius: 50%;
      border: 2.5px solid var(--accent);
      display: flex;
      flex-direction: column;
      align-items: center;
      justify-content: center;
      text-align: center;
      color: var(--accent);
      transform: rotate(-8deg);
      position: relative;
      background: var(--surface);
      box-shadow: var(--shadow-sm);
      user-select: none;
    }

    .official-seal::before {
      content: "";
      position: absolute;
      inset: 4px;
      border-radius: 50%;
      border: 1px dashed var(--accent);
    }

    .seal-num {
      font-family: var(--font-display);
      font-size: 1.65rem;
      font-weight: 700;
      line-height: 1;
    }

    .seal-label {
      font-size: 0.68rem;
      font-weight: 800;
      margin-top: 2px;
    }

    /* Hero Featured Advice */
    .hero-section {
      padding: 32px 0 22px;
    }

    .featured-card {
      background: var(--surface);
      border: 1.5px solid var(--border-strong);
      border-radius: var(--radius);
      padding: 28px 30px;
      box-shadow: var(--shadow-offset);
      position: relative;
      transition: transform 0.2s ease, opacity 0.2s ease;
    }

    .featured-card.swapping {
      opacity: 0.35;
      transform: translateY(4px);
    }

    .featured-header {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 12px;
      flex-wrap: wrap;
      margin-bottom: 18px;
      padding-bottom: 12px;
      border-bottom: 1px dashed var(--border-strong);
    }

    .featured-meta {
      display: flex;
      align-items: center;
      gap: 10px;
      flex-wrap: wrap;
    }

    .tip-badge {
      display: inline-flex;
      align-items: center;
      gap: 5px;
      padding: 4px 11px;
      border-radius: 999px;
      font-size: 0.82rem;
      font-weight: 700;
      background: var(--accent-soft);
      color: var(--accent);
    }

    .cat-badge {
      display: inline-flex;
      align-items: center;
      gap: 5px;
      padding: 4px 11px;
      border-radius: 999px;
      font-size: 0.82rem;
      font-weight: 600;
      background: var(--surface-alt);
      color: var(--ink-soft);
      border: 1px solid var(--border);
    }

    .disaster-meter {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      font-size: 0.82rem;
      font-weight: 600;
      color: var(--gold);
      background: var(--gold-soft);
      padding: 4px 11px;
      border-radius: 999px;
    }

    .featured-text {
      font-family: var(--font-display);
      font-size: clamp(1.55rem, 3vw, 2.25rem);
      font-weight: 700;
      line-height: 1.55;
      color: var(--ink);
      min-height: 3.1em;
      display: flex;
      align-items: center;
    }

    .featured-footer {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 14px;
      flex-wrap: wrap;
      margin-top: 22px;
      padding-top: 16px;
      border-top: 1px solid var(--border);
    }

    .hero-btn-group {
      display: flex;
      align-items: center;
      gap: 8px;
      flex-wrap: wrap;
    }

    .btn-primary {
      display: inline-flex;
      align-items: center;
      gap: 8px;
      padding: 10px 20px;
      border-radius: var(--radius-sm);
      border: none;
      background: var(--accent);
      color: #FFFDF8;
      font-weight: 700;
      font-size: 0.95rem;
      cursor: pointer;
      transition: background 0.16s ease, transform 0.16s ease;
    }

    .btn-primary:hover {
      background: var(--accent-hover);
      transform: translateY(-1px);
    }

    .btn-primary:active {
      transform: translateY(0);
    }

    .btn-secondary {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      padding: 9px 14px;
      border-radius: var(--radius-sm);
      border: 1px solid var(--border-strong);
      background: var(--surface);
      color: var(--ink);
      font-weight: 600;
      font-size: 0.88rem;
      cursor: pointer;
      transition: all 0.16s ease;
    }

    .btn-secondary:hover {
      border-color: var(--ink);
      background: var(--surface-alt);
    }

    .btn-secondary.active-fav {
      background: var(--accent-soft);
      border-color: var(--accent);
      color: var(--accent);
    }

    .shortcut-hint {
      font-size: 0.8rem;
      color: var(--ink-muted);
    }

    kbd {
      display: inline-block;
      padding: 1px 6px;
      border-radius: 5px;
      border: 1px solid var(--border-strong);
      background: var(--surface-alt);
      font-size: 0.76rem;
      font-family: inherit;
      font-weight: 700;
    }

    /* Compact Editorial Stats Rule */
    .stats-strip {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 16px;
      flex-wrap: wrap;
      padding: 14px 4px;
      margin: 8px 0 22px;
      border-top: 1px solid var(--border);
      border-bottom: 1px solid var(--border);
      font-size: 0.9rem;
      color: var(--ink-soft);
    }

    .stat-item strong {
      font-family: var(--font-display);
      font-size: 1.25rem;
      color: var(--ink);
      margin-left: 4px;
    }

    /* Controls Bar */
    .controls-wrap {
      display: flex;
      flex-direction: column;
      gap: 14px;
      margin-bottom: 22px;
    }

    .search-sort-row {
      display: flex;
      align-items: center;
      gap: 12px;
      flex-wrap: wrap;
    }

    .search-box {
      flex: 1;
      min-width: 220px;
      position: relative;
    }

    .search-input {
      width: 100%;
      padding: 11px 42px 11px 40px;
      border-radius: var(--radius-sm);
      border: 1.5px solid var(--border-strong);
      background: var(--surface);
      color: var(--ink);
      font-size: 0.95rem;
      outline: none;
      transition: border-color 0.18s ease, box-shadow 0.18s ease;
    }

    .search-input:focus {
      border-color: var(--accent);
      box-shadow: 0 0 0 3px var(--accent-soft);
    }

    .search-icon {
      position: absolute;
      right: 13px;
      top: 50%;
      transform: translateY(-50%);
      color: var(--ink-muted);
      pointer-events: none;
      font-size: 1rem;
    }

    .clear-search {
      position: absolute;
      left: 10px;
      top: 50%;
      transform: translateY(-50%);
      border: none;
      background: var(--surface-alt);
      color: var(--ink-soft);
      width: 24px;
      height: 24px;
      border-radius: 50%;
      cursor: pointer;
      display: none;
      align-items: center;
      justify-content: center;
      font-size: 0.85rem;
      font-weight: 700;
    }

    .clear-search.visible {
      display: inline-flex;
    }

    .sort-select {
      padding: 11px 14px;
      border-radius: var(--radius-sm);
      border: 1.5px solid var(--border-strong);
      background: var(--surface);
      color: var(--ink);
      font-weight: 600;
      font-size: 0.9rem;
      cursor: pointer;
      outline: none;
    }

    .sort-select:focus {
      border-color: var(--accent);
    }

    .tabs-scroll {
      display: flex;
      align-items: center;
      flex-wrap: wrap;
      gap: 8px;
      padding: 4px 2px 6px;
    }

    .tab-btn {
      display: inline-flex;
      align-items: center;
      gap: 6px;
      padding: 7px 14px;
      border-radius: 999px;
      border: 1px solid var(--border);
      background: var(--surface);
      color: var(--ink-soft);
      font-size: 0.86rem;
      font-weight: 600;
      cursor: pointer;
      white-space: nowrap;
      transition: all 0.16s ease;
    }

    .tab-btn:hover {
      border-color: var(--border-strong);
      color: var(--ink);
    }

    .tab-btn.active {
      background: var(--ink);
      color: var(--surface);
      border-color: var(--ink);
    }

    .tab-count {
      font-size: 0.75rem;
      opacity: 0.78;
      font-weight: 700;
    }

    .results-info {
      display: flex;
      align-items: center;
      justify-content: space-between;
      font-size: 0.88rem;
      color: var(--ink-muted);
      margin-bottom: 14px;
      flex-wrap: wrap;
      gap: 8px;
    }

    /* Tips Grid */
    .tips-grid {
      display: grid;
      grid-template-columns: repeat(3, minmax(0, 1fr));
      gap: 16px;
    }

    .tip-card {
      background: var(--surface);
      border: 1px solid var(--border);
      border-radius: var(--radius);
      padding: 18px 20px;
      display: flex;
      flex-direction: column;
      justify-content: space-between;
      gap: 14px;
      box-shadow: var(--shadow-sm);
      transition: transform 0.18s ease, border-color 0.18s ease, box-shadow 0.18s ease;
    }

    .tip-card:hover {
      transform: translateY(-2px);
      border-color: var(--border-strong);
      box-shadow: var(--shadow-card);
    }

    .tip-card-top {
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 8px;
    }

    .tip-card-meta {
      display: flex;
      align-items: center;
      gap: 8px;
      min-width: 0;
    }

    .tip-num {
      font-size: 0.8rem;
      font-weight: 800;
      color: var(--accent);
      font-variant-numeric: tabular-nums;
      flex-shrink: 0;
    }

    .tip-cat-label {
      font-size: 0.78rem;
      color: var(--ink-muted);
      font-weight: 600;
      white-space: nowrap;
      overflow: hidden;
      text-overflow: ellipsis;
    }

    .fav-mini {
      border: none;
      background: transparent;
      cursor: pointer;
      font-size: 1.05rem;
      padding: 2px 5px;
      border-radius: 6px;
      color: var(--ink-muted);
      transition: transform 0.15s ease, color 0.15s ease;
      line-height: 1;
    }

    .fav-mini:hover {
      transform: scale(1.18);
      color: var(--accent);
    }

    .fav-mini.saved {
      color: var(--accent);
    }

    .tip-card-body {
      font-size: 1.02rem;
      font-weight: 500;
      line-height: 1.7;
      color: var(--ink);
      cursor: pointer;
    }

    .tip-card-actions {
      display: flex;
      align-items: center;
      justify-content: space-between;
      padding-top: 10px;
      border-top: 1px dashed var(--border);
      font-size: 0.8rem;
      color: var(--ink-muted);
    }

    .mini-actions-row {
      display: flex;
      align-items: center;
      gap: 4px;
    }

    .mini-btn {
      border: none;
      background: transparent;
      color: var(--ink-soft);
      font-size: 0.8rem;
      font-weight: 600;
      padding: 4px 8px;
      border-radius: 6px;
      cursor: pointer;
      transition: background 0.15s ease, color 0.15s ease;
    }

    .mini-btn:hover {
      background: var(--surface-alt);
      color: var(--ink);
    }

    .risk-dots {
      font-size: 0.78rem;
      letter-spacing: 1px;
    }

    /* Empty State */
    .empty-state {
      grid-column: 1 / -1;
      text-align: center;
      padding: 54px 20px;
      background: var(--surface);
      border: 1.5px dashed var(--border-strong);
      border-radius: var(--radius);
    }

    .empty-state .emoji {
      font-size: 2.5rem;
      margin-bottom: 10px;
    }

    .empty-state h3 {
      font-family: var(--font-display);
      font-size: 1.6rem;
      margin-bottom: 6px;
    }

    .empty-state p {
      color: var(--ink-muted);
      margin-bottom: 18px;
    }

    /* Load More */
    .load-more-wrap {
      display: flex;
      flex-direction: column;
      align-items: center;
      gap: 10px;
      margin: 30px 0 18px;
    }

    .btn-load-more {
      padding: 12px 30px;
      border-radius: var(--radius-sm);
      border: 1.5px solid var(--ink);
      background: var(--surface);
      color: var(--ink);
      font-weight: 700;
      font-size: 0.95rem;
      cursor: pointer;
      transition: all 0.18s ease;
    }

    .btn-load-more:hover {
      background: var(--ink);
      color: var(--surface);
    }

    .progress-note {
      font-size: 0.84rem;
      color: var(--ink-muted);
    }

    /* Footer */
    .site-footer {
      margin-top: 44px;
      padding: 28px 0 40px;
      border-top: 2px solid var(--ink);
      color: var(--ink-soft);
      font-size: 0.88rem;
    }

    .footer-grid {
      display: flex;
      align-items: flex-start;
      justify-content: space-between;
      gap: 24px;
      flex-wrap: wrap;
    }

    .footer-brand {
      max-width: 560px;
    }

    .footer-brand h4 {
      font-family: var(--font-display);
      font-size: 1.4rem;
      color: var(--ink);
      margin-bottom: 6px;
    }

    .footer-disclaimer {
      font-size: 0.82rem;
      color: var(--ink-muted);
      line-height: 1.6;
    }

    .footer-links {
      display: flex;
      gap: 8px;
      flex-wrap: wrap;
    }

    .dev-contact-card {
      margin-top: 22px;
      padding: 18px 20px;
      border-radius: var(--radius);
      border: 1.5px solid var(--border-strong);
      background: var(--surface);
      display: flex;
      align-items: center;
      justify-content: space-between;
      gap: 16px;
      flex-wrap: wrap;
      box-shadow: var(--shadow-sm);
    }

    .dev-contact-info h5 {
      font-family: var(--font-display);
      font-size: 1.25rem;
      color: var(--ink);
      margin-bottom: 4px;
    }

    .dev-contact-info p {
      font-size: 0.84rem;
      color: var(--ink-muted);
    }

    .dev-phone {
      margin-top: 6px;
      font-size: 0.96rem;
      font-weight: 800;
      color: var(--ink);
      direction: ltr;
      unicode-bidi: isolate;
      display: inline-block;
    }

    .dev-contact-actions {
      display: flex;
      align-items: center;
      gap: 8px;
      flex-wrap: wrap;
    }

    .btn-whatsapp {
      display: inline-flex;
      align-items: center;
      gap: 7px;
      padding: 10px 18px;
      border-radius: var(--radius-sm);
      background: #25D366;
      color: #0B1F12;
      font-weight: 800;
      font-size: 0.9rem;
      transition: transform 0.15s ease, filter 0.15s ease;
    }

    .btn-whatsapp:hover {
      filter: brightness(0.95);
      transform: translateY(-1px);
    }

    .footer-copy {
      margin-top: 20px;
      padding-top: 14px;
      border-top: 1px solid var(--border);
      text-align: center;
      font-size: 0.82rem;
      color: var(--ink-muted);
    }

    /* Modal */
    .modal-backdrop {
      position: fixed;
      inset: 0;
      background: rgba(20, 15, 11, 0.65);
      backdrop-filter: blur(3px);
      display: none;
      align-items: center;
      justify-content: center;
      padding: 18px;
      z-index: 1000;
    }

    .modal-backdrop.open {
      display: flex;
    }

    .modal-dialog {
      width: 100%;
      max-width: 560px;
      background: var(--surface);
      border: 1.5px solid var(--border-strong);
      border-radius: var(--radius);
      padding: 24px;
      box-shadow: 0 24px 60px rgba(0, 0, 0, 0.35);
      position: relative;
      max-height: 92vh;
      overflow-y: auto;
    }

    .modal-close {
      position: absolute;
      top: 14px;
      left: 14px;
      width: 34px;
      height: 34px;
      border-radius: 50%;
      border: 1px solid var(--border);
      background: var(--surface-alt);
      color: var(--ink);
      cursor: pointer;
      font-size: 1.1rem;
      display: inline-flex;
      align-items: center;
      justify-content: center;
    }

    .modal-close:hover {
      border-color: var(--accent);
      color: var(--accent);
    }

    .modal-title {
      font-family: var(--font-display);
      font-size: 1.6rem;
      margin-bottom: 14px;
      padding-left: 42px;
    }

    .poster-preview {
      background: #FAF4E8;
      color: #1E1814;
      border: 2px solid #1E1814;
      border-radius: 12px;
      padding: 28px 26px;
      text-align: center;
      position: relative;
      margin-bottom: 18px;
    }

    .poster-preview::before {
      content: "";
      position: absolute;
      inset: 7px;
      border: 1px dashed #C4B297;
      border-radius: 7px;
      pointer-events: none;
    }

    .poster-kicker {
      font-size: 0.78rem;
      font-weight: 800;
      color: #BD3621;
      margin-bottom: 12px;
    }

    .poster-quote {
      font-family: var(--font-display);
      font-size: 1.55rem;
      font-weight: 700;
      line-height: 1.6;
      margin-bottom: 14px;
    }

    .poster-footer {
      font-size: 0.8rem;
      color: #6B5E52;
      font-weight: 600;
    }

    .modal-actions {
      display: flex;
      flex-wrap: wrap;
      gap: 8px;
    }

    /* Form */
    .form-group {
      margin-bottom: 14px;
    }

    .form-label {
      display: block;
      font-weight: 700;
      font-size: 0.88rem;
      margin-bottom: 6px;
      color: var(--ink-soft);
    }

    .form-textarea, .form-select {
      width: 100%;
      padding: 10px 12px;
      border-radius: var(--radius-sm);
      border: 1.5px solid var(--border-strong);
      background: var(--bg);
      color: var(--ink);
      outline: none;
    }

    .form-textarea {
      min-height: 110px;
      resize: vertical;
      line-height: 1.6;
    }

    .form-textarea:focus, .form-select:focus {
      border-color: var(--accent);
    }

    /* Toast */
    .toast {
      position: fixed;
      bottom: 24px;
      left: 50%;
      transform: translateX(-50%) translateY(20px);
      background: var(--ink);
      color: var(--surface);
      padding: 10px 20px;
      border-radius: 999px;
      font-size: 0.9rem;
      font-weight: 700;
      box-shadow: 0 10px 25px rgba(0, 0, 0, 0.25);
      opacity: 0;
      pointer-events: none;
      transition: opacity 0.2s ease, transform 0.2s ease;
      z-index: 1200;
      white-space: nowrap;
    }

    .toast.show {
      opacity: 1;
      transform: translateX(-50%) translateY(0);
    }

    .back-to-top {
      position: fixed;
      bottom: 22px;
      right: 22px;
      width: 42px;
      height: 42px;
      border-radius: 50%;
      border: 1.5px solid var(--border-strong);
      background: var(--surface);
      color: var(--ink);
      cursor: pointer;
      display: none;
      align-items: center;
      justify-content: center;
      box-shadow: var(--shadow-card);
      font-size: 1.1rem;
      font-weight: 700;
      z-index: 900;
    }

    .back-to-top.visible {
      display: inline-flex;
    }

    .back-to-top:hover {
      border-color: var(--accent);
      color: var(--accent);
    }

    /* Responsive */
    @media (max-width: 960px) {
      .tips-grid {
        grid-template-columns: repeat(2, minmax(0, 1fr));
      }
    }

    @media (max-width: 640px) {
      .masthead-main {
        flex-direction: column-reverse;
        align-items: flex-start;
        gap: 14px;
        padding: 18px 0 10px;
      }

      .official-seal {
        width: 72px;
        height: 72px;
        transform: rotate(-6deg);
      }

      .seal-num {
        font-size: 1.25rem;
      }

      .seal-label {
        font-size: 0.58rem;
      }

      .featured-card {
        padding: 20px 18px;
        box-shadow: 4px 4px 0px var(--border);
      }

      .tips-grid {
        grid-template-columns: 1fr;
      }

      .tabs-scroll {
        flex-wrap: nowrap;
        overflow-x: auto;
        scrollbar-width: none;
        -webkit-overflow-scrolling: touch;
      }

      .tabs-scroll::-webkit-scrollbar {
        display: none;
      }

      .shortcut-hint {
        display: none;
      }

      .featured-footer {
        flex-direction: column;
        align-items: stretch;
      }

      .hero-btn-group {
        justify-content: flex-start;
      }

      .btn-primary {
        flex: 1;
        justify-content: center;
      }
    }
  </style>
</head>
<body>
  <header class="masthead">
    <div class="container">
      <div class="masthead-top">
        <div class="edition-meta">
          <span>الإصدار الأول</span>
          <span class="edition-dot">•</span>
          <span>موسوعة الحماقة التطبيقية</span>
          <span class="edition-dot">•</span>
          <span id="mastheadDate"></span>
        </div>
        <div class="top-actions">
          <button type="button" class="icon-btn" id="openAddModalBtn" aria-label="أضف نصيحة جديدة">
            <span>＋</span>
            <span>أضف نصيحة</span>
          </button>
          <button type="button" class="icon-btn" id="themeToggleBtn" aria-label="تبديل المظهر">
            <span id="themeIcon">🌙</span>
            <span id="themeLabel">داكن</span>
          </button>
        </div>
      </div>

      <div class="masthead-main">
        <div class="brand-copy">
          <h1 class="site-title">نصائح كافلجين للحمقى والمغفلين</h1>
          <p class="site-subtitle">المرجع الرسمي غير المعتمد لاتخاذ أسوأ قرارات حياتك بثقة تامة وابتسامة عريضة — 1000 نصيحة مضحكة في عشر فئات يومية.</p>
        </div>
        <div class="official-seal" aria-hidden="true">
          <span class="seal-num" id="sealTotal">1000</span>
          <span class="seal-label">نصيحة معتمدة</span>
        </div>
      </div>
    </div>
  </header>

  <main class="container">
    <!-- Hero Featured Advice -->
    <section class="hero-section" aria-label="نصيحة اللحظة">
      <article class="featured-card" id="featuredCard">
        <div class="featured-header">
          <div class="featured-meta">
            <span class="tip-badge" id="featuredNum">نصيحة #1</span>
            <span class="cat-badge" id="featuredCat">المال والاقتصاد</span>
          </div>
          <div class="disaster-meter" id="featuredRisk" title="معدل الكارثة عند التطبيق">
            <span>معدل الكارثة:</span>
            <span id="featuredRiskIcons">🔥🔥🔥</span>
          </div>
        </div>

        <p class="featured-text" id="featuredText"></p>

        <div class="featured-footer">
          <div class="hero-btn-group">
            <button type="button" class="btn-primary" id="randomBtn">
              <span>🎲</span>
              <span>نصيحة عشوائية</span>
            </button>
            <button type="button" class="btn-secondary" id="prevBtn" title="السابقة">→ السابقة</button>
            <button type="button" class="btn-secondary" id="nextBtn" title="التالية">التالية ←</button>
            <button type="button" class="btn-secondary" id="copyFeaturedBtn">📋 نسخ</button>
            <button type="button" class="btn-secondary" id="favFeaturedBtn">♡ حفظ</button>
            <button type="button" class="btn-secondary" id="cardFeaturedBtn">🖼️ بطاقة</button>
          </div>
          <div class="shortcut-hint">اضغط <kbd>Space</kbd> لنصيحة جديدة</div>
        </div>
      </article>
    </section>

    <!-- Stats Strip -->
    <section class="stats-strip" aria-label="إحصائيات الموقع">
      <div class="stat-item"><strong id="statTotal">1000</strong> نصيحة في الموسوعة</div>
      <div class="stat-item"><strong>10</strong> تصنيفات ساخرة</div>
      <div class="stat-item"><strong id="statFavs">0</strong> في مفضلتك</div>
      <div class="stat-item"><strong id="statRead">1</strong> نصيحة تصفحتها في هذه الجلسة</div>
    </section>

    <!-- Search & Filters -->
    <section class="controls-wrap" aria-label="البحث والتصفية">
      <div class="search-sort-row">
        <div class="search-box">
          <span class="search-icon" aria-hidden="true">🔍</span>
          <input
            type="search"
            id="searchInput"
            class="search-input"
            placeholder="ابحث بكلمة (مثل: راتب، بيتزا، مدير) أو برقم النصيحة (#42)..."
            aria-label="ابحث في النصائح"
          />
          <button type="button" class="clear-search" id="clearSearchBtn" aria-label="مسح البحث">×</button>
        </div>

        <select id="sortSelect" class="sort-select" aria-label="ترتيب النصائح">
          <option value="asc">بالترتيب (1 ← 1000)</option>
          <option value="desc">الأحدث أولاً (1000 → 1)</option>
          <option value="random">ترتيب عشوائي</option>
          <option value="risk">الأكثر كارثية أولاً</option>
        </select>
      </div>

      <div class="tabs-scroll" id="categoryTabs" role="tablist" aria-label="تصنيفات النصائح"></div>
    </section>

    <div class="results-info">
      <span id="resultsCountText">عرض 24 من أصل 1000 نصيحة</span>
      <span id="activeFilterLabel"></span>
    </div>

    <!-- Tips Grid -->
    <section class="tips-grid" id="tipsGrid" aria-live="polite"></section>

    <!-- Load More -->
    <div class="load-more-wrap" id="loadMoreWrap">
      <button type="button" class="btn-load-more" id="loadMoreBtn">عرض 24 نصيحة إضافية</button>
      <span class="progress-note" id="progressNote"></span>
    </div>
  </main>

  <footer class="site-footer">
    <div class="container">
      <div class="footer-grid">
        <div class="footer-brand">
          <h4>نصائح كافلجين للحمقى والمغفلين</h4>
          <p class="footer-disclaimer">
            تنبيه قانوني غير قانوني: جميع النصائح الواردة في هذا الموقع مكتوبة للضحك والترفيه الخالص. مؤسسة كافلجين الوهمية غير مسؤولة عن أي إفلاس، طلاق، حريق مطبخ، رسوب، أو فصل من العمل ينتج عن تطبيق هذه النصائح بحرفيتها.
          </p>
        </div>
        <div class="footer-links">
          <button type="button" class="btn-secondary" id="exportFavsBtn">⬇️ تصدير المفضلة (.txt)</button>
          <button type="button" class="btn-secondary" id="randomFooterBtn">🎲 فاجئني بنصيحة</button>
        </div>
      </div>
      <div class="dev-contact-card" aria-label="التواصل مع المطور">
        <div class="dev-contact-info">
          <h5>التواصل مع المطور</h5>
          <p>عندك فكرة، ملاحظة، أو نصيحة مجنونة حابب نضيفها للموقع؟ تواصل معي مباشرة عبر واتساب.</p>
          <span class="dev-phone">+249 12 661 9924</span>
        </div>
        <div class="dev-contact-actions">
          <a
            class="btn-whatsapp"
            href="https://wa.me/249126619924?text=%D8%A7%D9%84%D8%B3%D9%84%D8%A7%D9%85%20%D8%B9%D9%84%D9%8A%D9%83%D9%85%D8%8C%20%D8%AC%D9%8A%D8%AA%D9%83%20%D9%85%D9%86%20%D9%85%D9%88%D9%82%D8%B9%20%D9%86%D8%B5%D8%A7%D8%A6%D8%AD%20%D9%83%D8%A7%D9%81%D9%84%D8%AC%D9%8A%D9%86"
            target="_blank"
            rel="noopener noreferrer"
          >💬 تواصل عبر واتساب</a>
          <a class="btn-secondary" href="tel:+249126619924">📞 اتصال</a>
          <button type="button" class="btn-secondary" id="copyDevPhoneBtn">📋 نسخ الرقم</button>
        </div>
      </div>

      <div class="footer-copy">
        © <span id="footerYear"></span> نصائح كافلجين للحمقى والمغفلين — صنع بابتسامة و1000 فكرة مضحكة.
      </div>
    </div>
  </footer>

  <!-- Focus / Share Card Modal -->
  <div class="modal-backdrop" id="shareModal" role="dialog" aria-modal="true" aria-labelledby="shareModalTitle">
    <div class="modal-dialog">
      <button type="button" class="modal-close" data-close="shareModal" aria-label="إغلاق">×</button>
      <h2 class="modal-title" id="shareModalTitle">بطاقة النصيحة</h2>

      <div class="poster-preview">
        <div class="poster-kicker" id="modalMeta">نصيحة كافلجين #1 · المال والاقتصاد</div>
        <div class="poster-quote" id="modalQuote"></div>
        <div class="poster-footer">— نصائح كافلجين للحمقى والمغفلين</div>
      </div>

      <div class="modal-actions">
        <button type="button" class="btn-primary" id="downloadPngBtn">🖼️ تحميل كصورة PNG</button>
        <button type="button" class="btn-secondary" id="modalCopyBtn">📋 نسخ النص</button>
        <a class="btn-secondary" id="modalWaLink" target="_blank" rel="noopener noreferrer">واتساب</a>
        <a class="btn-secondary" id="modalXLink" target="_blank" rel="noopener noreferrer">مشاركة X</a>
      </div>
    </div>
  </div>

  <!-- Add Custom Tip Modal -->
  <div class="modal-backdrop" id="addModal" role="dialog" aria-modal="true" aria-labelledby="addModalTitle">
    <div class="modal-dialog">
      <button type="button" class="modal-close" data-close="addModal" aria-label="إغلاق">×</button>
      <h2 class="modal-title" id="addModalTitle">أضف نصيحتك المضحكة</h2>
      <form id="addTipForm">
        <div class="form-group">
          <label class="form-label" for="customTipCategory">التصنيف</label>
          <select id="customTipCategory" class="form-select"></select>
        </div>
        <div class="form-group">
          <label class="form-label" for="customTipText">نص النصيحة</label>
          <textarea
            id="customTipText"
            class="form-textarea"
            maxlength="280"
            placeholder="اكتب نصيحتك الساخرة هنا (تُحفظ محلياً في متصفحك وتظهر في الموقع مباشرة)..."
            required
          ></textarea>
        </div>
        <div class="modal-actions">
          <button type="submit" class="btn-primary">إضافة النصيحة</button>
          <button type="button" class="btn-secondary" data-close="addModal">إلغاء</button>
        </div>
      </form>
    </div>
  </div>

  <button type="button" class="back-to-top" id="backToTopBtn" aria-label="العودة للأعلى">↑</button>
  <div class="toast" id="toast" role="status" aria-live="polite"></div>

  <script>
    const CATEGORIES = __CATEGORIES_JSON__;
    const BASE_TIPS = __TIPS_JSON__;
    const PAGE_SIZE = 24;

    const STORAGE_KEYS = {
      theme: "karbingin_theme",
      favs: "karbingin_favs_v1",
      custom: "karbingin_custom_tips_v1"
    };

    const catMap = Object.fromEntries(CATEGORIES.map(c => [c.id, c]));

    function loadJson(key, fallback) {
      try {
        const raw = localStorage.getItem(key);
        return raw ? JSON.parse(raw) : fallback;
      } catch {
        return fallback;
      }
    }

    function saveJson(key, value) {
      try {
        localStorage.setItem(key, JSON.stringify(value));
      } catch {}
    }

    let favorites = new Set(loadJson(STORAGE_KEYS.favs, []));
    let customTips = loadJson(STORAGE_KEYS.custom, []);
    let readCount = 1;
    let activeCategory = "all";
    let searchQuery = "";
    let sortMode = "asc";
    let visibleLimit = PAGE_SIZE;
    let currentFiltered = [];
    let currentFeaturedId = 1;
    let activeModalTip = null;
    let shuffledCache = null;

    function getAllTips() {
      return [...BASE_TIPS, ...customTips];
    }

    function findTipById(id) {
      return getAllTips().find(t => t.id === id) || BASE_TIPS[0];
    }

    function formatRisk(risk) {
      return "🔥".repeat(Math.max(1, Math.min(5, risk || 3)));
    }

    function formatShareText(tip) {
      const cat = catMap[tip.cat];
      return `«${tip.text}»\n\n— نصائح كافلجين للحمقى والمغفلين #${tip.id}${cat ? " (" + cat.name + ")" : ""}`;
    }

    // Toast
    let toastTimer = null;
    function showToast(msg) {
      const el = document.getElementById("toast");
      el.textContent = msg;
      el.classList.add("show");
      clearTimeout(toastTimer);
      toastTimer = setTimeout(() => el.classList.remove("show"), 2200);
    }

    // Clipboard
    async function copyText(text) {
      try {
        if (navigator.clipboard && window.isSecureContext) {
          await navigator.clipboard.writeText(text);
        } else {
          const ta = document.createElement("textarea");
          ta.value = text;
          ta.style.position = "fixed";
          ta.style.opacity = "0";
          document.body.appendChild(ta);
          ta.focus();
          ta.select();
          document.execCommand("copy");
          document.body.removeChild(ta);
        }
        showToast("تم نسخ النصيحة! جاهزة للمشاركة");
      } catch {
        showToast("تعذّر النسخ تلقائياً، جرّب تحديد النص يدوياً");
      }
    }

    // Theme
    function applyTheme(theme) {
      document.documentElement.setAttribute("data-theme", theme);
      const isDark = theme === "dark";
      document.getElementById("themeIcon").textContent = isDark ? "☀️" : "🌙";
      document.getElementById("themeLabel").textContent = isDark ? "فاتح" : "داكن";
      const meta = document.querySelector('meta[name="theme-color"]');
      if (meta) meta.setAttribute("content", isDark ? "#171310" : "#FAF4E8");
    }

    function toggleTheme() {
      const current = document.documentElement.getAttribute("data-theme") === "dark" ? "dark" : "light";
      const next = current === "dark" ? "light" : "dark";
      applyTheme(next);
      try { localStorage.setItem(STORAGE_KEYS.theme, next); } catch {}
    }

    // Favorites
    function toggleFavorite(id) {
      if (favorites.has(id)) {
        favorites.delete(id);
        showToast("تمت الإزالة من المفضلة");
      } else {
        favorites.add(id);
        showToast("تم حفظ النصيحة في المفضلة ♥");
      }
      saveJson(STORAGE_KEYS.favs, [...favorites]);
      updateStats();
      renderFeatured(findTipById(currentFeaturedId), false);
      renderTabs();
      renderGrid();
    }

    // Featured Tip
    function renderFeatured(tip, animate = true) {
      currentFeaturedId = tip.id;
      const card = document.getElementById("featuredCard");
      const updateContent = () => {
        const cat = catMap[tip.cat];
        document.getElementById("featuredNum").textContent = tip.isCustom ? `إضافتك #${tip.id}` : `نصيحة #${tip.id}`;
        document.getElementById("featuredCat").textContent = cat ? `${cat.icon} ${cat.name}` : "متنوع";
        document.getElementById("featuredRiskIcons").textContent = formatRisk(tip.risk);
        document.getElementById("featuredText").textContent = tip.text;
        const favBtn = document.getElementById("favFeaturedBtn");
        const saved = favorites.has(tip.id);
        favBtn.textContent = saved ? "♥ محفوظة" : "♡ حفظ";
        favBtn.classList.toggle("active-fav", saved);
      };

      if (!animate) {
        updateContent();
        return;
      }
      card.classList.add("swapping");
      setTimeout(() => {
        updateContent();
        card.classList.remove("swapping");
      }, 130);
    }

    function showRandomTip() {
      const pool = getAllTips();
      if (pool.length <= 1) return;
      let next;
      do {
        next = pool[Math.floor(Math.random() * pool.length)];
      } while (next.id === currentFeaturedId);
      readCount++;
      updateStats();
      renderFeatured(next, true);
    }

    function stepFeatured(delta) {
      const pool = getAllTips();
      const idx = pool.findIndex(t => t.id === currentFeaturedId);
      const nextIdx = (idx + delta + pool.length) % pool.length;
      readCount++;
      updateStats();
      renderFeatured(pool[nextIdx], true);
    }

    // Stats
    function updateStats() {
      const total = getAllTips().length;
      document.getElementById("statTotal").textContent = String(total);
      document.getElementById("sealTotal").textContent = String(total);
      document.getElementById("statFavs").textContent = String(favorites.size);
      document.getElementById("statRead").textContent = String(readCount);
    }

    // Normalize Arabic for forgiving search
    function normalizeAr(str) {
      return (str || "")
        .toLowerCase()
        .replace(/[\u064B-\u065F]/g, "")
        .replace(/[إأآا]/g, "ا")
        .replace(/ة/g, "ه")
        .replace(/ى/g, "ي");
    }

    // Filtering & Sorting
    function computeFiltered() {
      const all = getAllTips();
      const rawQ = searchQuery.trim();
      const numMatch = rawQ.match(/^#?(\d+)$/);
      const normQ = normalizeAr(rawQ);

      let list = all.filter(tip => {
        if (activeCategory === "favs" && !favorites.has(tip.id)) return false;
        if (activeCategory === "custom" && !tip.isCustom) return false;
        if (activeCategory !== "all" && activeCategory !== "favs" && activeCategory !== "custom" && tip.cat !== activeCategory) return false;

        if (!rawQ) return true;
        if (numMatch) {
          return String(tip.id) === numMatch[1] || normalizeAr(tip.text).includes(normQ);
        }
        const catName = catMap[tip.cat]?.name || "";
        return normalizeAr(tip.text).includes(normQ) || normalizeAr(catName).includes(normQ);
      });

      if (sortMode === "asc") {
        list.sort((a, b) => a.id - b.id);
      } else if (sortMode === "desc") {
        list.sort((a, b) => b.id - a.id);
      } else if (sortMode === "risk") {
        list.sort((a, b) => (b.risk - a.risk) || (a.id - b.id));
      } else if (sortMode === "random") {
        if (!shuffledCache) {
          shuffledCache = new Map();
          all.forEach(t => shuffledCache.set(t.id, Math.random()));
        }
        list.sort((a, b) => (shuffledCache.get(a.id) ?? 0) - (shuffledCache.get(b.id) ?? 0));
      }

      currentFiltered = list;
      return list;
    }

    // Category Tabs
    function renderTabs() {
      const all = getAllTips();
      const tabsEl = document.getElementById("categoryTabs");
      const counts = {};
      all.forEach(t => { counts[t.cat] = (counts[t.cat] || 0) + 1; });

      const tabs = [
        { id: "all", name: "الكل", icon: "✨", count: all.length },
        { id: "favs", name: "المفضلة", icon: "♥", count: favorites.size },
      ];
      if (customTips.length > 0) {
        tabs.push({ id: "custom", name: "إضافاتك", icon: "✍️", count: customTips.length });
      }
      CATEGORIES.forEach(c => {
        tabs.push({ id: c.id, name: c.name, icon: c.icon, count: counts[c.id] || 0 });
      });

      tabsEl.innerHTML = tabs.map(tab => `
        <button
          type="button"
          role="tab"
          aria-selected="${activeCategory === tab.id}"
          class="tab-btn ${activeCategory === tab.id ? "active" : ""}"
          data-cat="${tab.id}"
        >
          <span>${tab.icon}</span>
          <span>${tab.name}</span>
          <span class="tab-count">${tab.count}</span>
        </button>
      `).join("");
    }

    function escapeHtml(s) {
      return String(s)
        .replace(/&/g, "&amp;")
        .replace(/</g, "&lt;")
        .replace(/>/g, "&gt;")
        .replace(/"/g, "&quot;")
        .replace(/'/g, "&#39;");
    }

    // Render Grid
    function renderGrid() {
      const list = computeFiltered();
      const grid = document.getElementById("tipsGrid");
      const slice = list.slice(0, visibleLimit);

      const resultsText = document.getElementById("resultsCountText");
      const filterLabel = document.getElementById("activeFilterLabel");
      if (list.length === 0) {
        resultsText.textContent = "لا توجد نصائح مطابقة";
      } else {
        resultsText.textContent = `عرض ${slice.length} من أصل ${list.length} نصيحة`;
      }

      if (activeCategory === "favs") {
        filterLabel.textContent = "تصفية: مفضلتك فقط";
      } else if (activeCategory === "custom") {
        filterLabel.textContent = "تصفية: النصائح التي أضفتها";
      } else if (activeCategory !== "all" && catMap[activeCategory]) {
        filterLabel.textContent = `التصنيف: ${catMap[activeCategory].name}`;
      } else {
        filterLabel.textContent = "";
      }

      if (slice.length === 0) {
        grid.innerHTML = `
          <div class="empty-state">
            <div class="emoji">🤷‍♂️</div>
            <h3>حتى كافلجين احتار هنا!</h3>
            <p>${activeCategory === "favs"
              ? "لم تحفظ أي نصيحة في المفضلة بعد. اضغط على أيقونة القلب لحفظ أفضل الكوارث."
              : "لم نجد نصيحة تطابق بحثك الحالي. جرّب كلمة أخرى أو أعد ضبط التصفية."}</p>
            <button type="button" class="btn-primary" id="resetFiltersBtn">عرض كل النصائح</button>
          </div>
        `;
        const resetBtn = document.getElementById("resetFiltersBtn");
        if (resetBtn) {
          resetBtn.addEventListener("click", () => {
            activeCategory = "all";
            searchQuery = "";
            document.getElementById("searchInput").value = "";
            document.getElementById("clearSearchBtn").classList.remove("visible");
            visibleLimit = PAGE_SIZE;
            renderTabs();
            renderGrid();
          });
        }
      } else {
        grid.innerHTML = slice.map(tip => {
          const cat = catMap[tip.cat];
          const saved = favorites.has(tip.id);
          return `
            <article class="tip-card">
              <div>
                <div class="tip-card-top">
                  <div class="tip-card-meta">
                    <span class="tip-num">#${tip.id}</span>
                    <span class="tip-cat-label">${cat ? `${cat.icon} ${cat.name}` : "متنوع"}${tip.isCustom ? " · خاص" : ""}</span>
                  </div>
                  <button
                    type="button"
                    class="fav-mini ${saved ? "saved" : ""}"
                    data-action="fav"
                    data-id="${tip.id}"
                    title="${saved ? "إزالة من المفضلة" : "حفظ في المفضلة"}"
                    aria-label="حفظ في المفضلة"
                  >${saved ? "♥" : "♡"}</button>
                </div>
                <p class="tip-card-body" data-action="open" data-id="${tip.id}">${escapeHtml(tip.text)}</p>
              </div>
              <div class="tip-card-actions">
                <span class="risk-dots" title="معدل الكارثة: ${tip.risk}/5">${formatRisk(tip.risk)}</span>
                <div class="mini-actions-row">
                  <button type="button" class="mini-btn" data-action="copy" data-id="${tip.id}">نسخ</button>
                  <button type="button" class="mini-btn" data-action="open" data-id="${tip.id}">بطاقة</button>
                  ${tip.isCustom ? `<button type="button" class="mini-btn" data-action="delete" data-id="${tip.id}" style="color:var(--accent)">حذف</button>` : ""}
                </div>
              </div>
            </article>
          `;
        }).join("");
      }

      const loadMoreWrap = document.getElementById("loadMoreWrap");
      const loadMoreBtn = document.getElementById("loadMoreBtn");
      const progressNote = document.getElementById("progressNote");
      const remaining = list.length - slice.length;

      if (remaining > 0) {
        loadMoreWrap.style.display = "flex";
        const nextBatch = Math.min(PAGE_SIZE, remaining);
        loadMoreBtn.textContent = `عرض ${nextBatch} نصيحة إضافية`;
        progressNote.textContent = `تبقّت ${remaining} نصيحة أخرى`;
      } else {
        loadMoreWrap.style.display = list.length > PAGE_SIZE ? "flex" : "none";
        loadMoreBtn.style.display = remaining > 0 ? "inline-block" : "none";
        progressNote.textContent = list.length > 0 ? "وصلت إلى نهاية القائمة — مبروك على صبرك!" : "";
      }
      if (remaining > 0) loadMoreBtn.style.display = "inline-block";
    }

    // Share / Focus Modal
    function openShareModal(tip) {
      activeModalTip = tip;
      const cat = catMap[tip.cat];
      document.getElementById("modalMeta").textContent = `نصيحة كافلجين #${tip.id}${cat ? " · " + cat.name : ""}`;
      document.getElementById("modalQuote").textContent = `«${tip.text}»`;
      const encoded = encodeURIComponent(formatShareText(tip));
      document.getElementById("modalWaLink").href = `https://wa.me/?text=${encoded}`;
      document.getElementById("modalXLink").href = `https://twitter.com/intent/tweet?text=${encoded}`;
      document.getElementById("shareModal").classList.add("open");
      readCount++;
      updateStats();
    }

    function closeModal(id) {
      document.getElementById(id).classList.remove("open");
    }

    // Draw shareable PNG poster using Canvas
    function downloadTipPng(tip) {
      const canvas = document.createElement("canvas");
      const W = 1080;
      const H = 1080;
      canvas.width = W;
      canvas.height = H;
      const ctx = canvas.getContext("2d");

      // Warm cream background
      ctx.fillStyle = "#FAF4E8";
      ctx.fillRect(0, 0, W, H);

      // Subtle borders
      ctx.strokeStyle = "#1E1814";
      ctx.lineWidth = 10;
      ctx.strokeRect(48, 48, W - 96, H - 96);

      ctx.strokeStyle = "#C4B297";
      ctx.lineWidth = 3;
      ctx.setLineDash([12, 8]);
      ctx.strokeRect(72, 72, W - 144, H - 144);
      ctx.setLineDash([]);

      // Header kicker
      const cat = catMap[tip.cat];
      ctx.direction = "rtl";
      ctx.textAlign = "center";
      ctx.fillStyle = "#BD3621";
      ctx.font = "700 34px 'Cairo', 'Segoe UI', Tahoma, sans-serif";
      ctx.fillText(`نصيحة رقم #${tip.id}${cat ? "  •  " + cat.name : ""}`, W / 2, 195);

      // Decorative rule
      ctx.strokeStyle = "#BD3621";
      ctx.lineWidth = 3;
      ctx.beginPath();
      ctx.moveTo(W / 2 - 110, 232);
      ctx.lineTo(W / 2 + 110, 232);
      ctx.stroke();

      // Wrap quote text
      ctx.fillStyle = "#1E1814";
      ctx.font = "700 58px 'Amiri', 'Traditional Arabic', Georgia, serif";
      const maxWidth = W - 240;
      const words = `«${tip.text}»`.split(/\s+/);
      const lines = [];
      let line = "";
      for (const word of words) {
        const test = line ? line + " " + word : word;
        if (ctx.measureText(test).width > maxWidth && line) {
          lines.push(line);
          line = word;
        } else {
          line = test;
        }
      }
      if (line) lines.push(line);

      const lineHeight = 96;
      const totalH = lines.length * lineHeight;
      let startY = (H / 2) - (totalH / 2) + 46;
      for (const l of lines) {
        ctx.fillText(l, W / 2, startY);
        startY += lineHeight;
      }

      // Risk meter
      ctx.fillStyle = "#B9770E";
      ctx.font = "600 30px 'Cairo', 'Segoe UI', Tahoma, sans-serif";
      ctx.fillText(`معدل الكارثة: ${formatRisk(tip.risk)}`, W / 2, H - 230);

      // Brand footer
      ctx.fillStyle = "#1E1814";
      ctx.font = "700 38px 'Amiri', 'Traditional Arabic', Georgia, serif";
      ctx.fillText("نصائح كافلجين للحمقى والمغفلين", W / 2, H - 150);

      ctx.fillStyle = "#7F7062";
      ctx.font = "600 24px 'Cairo', 'Segoe UI', Tahoma, sans-serif";
      ctx.fillText("الطبعة الأولى — 1000 نصيحة مضحكة", W / 2, H - 108);

      const link = document.createElement("a");
      link.download = `karbingin-tip-${tip.id}.png`;
      link.href = canvas.toDataURL("image/png");
      link.click();
      showToast("تم تحميل بطاقة النصيحة كصورة PNG!");
    }

    // Export Favorites
    function exportFavorites() {
      if (favorites.size === 0) {
        showToast("مفضلتك فارغة حالياً — احفظ بعض النصائح أولاً!");
        return;
      }
      const list = getAllTips().filter(t => favorites.has(t.id));
      const content = [
        "=== مفضلة نصائح كافلجين للحمقى والمغفلين ===",
        `عدد النصائح المحفوظة: ${list.length}`,
        "",
        ...list.map(t => `#${t.id} [${catMap[t.cat]?.name || "متنوع"}]: ${t.text}`)
      ].join("\n\n");
      const blob = new Blob([content], { type: "text/plain;charset=utf-8" });
      const url = URL.createObjectURL(blob);
      const a = document.createElement("a");
      a.href = url;
      a.download = "karbingin-favorites.txt";
      a.click();
      URL.revokeObjectURL(url);
      showToast("تم تصدير مفضلتك بنجاح!");
    }

    // Init
    function init() {
      const savedTheme = (() => {
        try { return localStorage.getItem(STORAGE_KEYS.theme); } catch { return null; }
      })();
      applyTheme(savedTheme === "dark" ? "dark" : "light");

      const now = new Date();
      document.getElementById("footerYear").textContent = now.getFullYear();
      document.getElementById("mastheadDate").textContent = now.toLocaleDateString("ar-EG", {
        weekday: "long",
        year: "numeric",
        month: "long",
        day: "numeric"
      });

      // Populate custom tip category dropdown
      const catSelect = document.getElementById("customTipCategory");
      catSelect.innerHTML = CATEGORIES.map(c => `<option value="${c.id}">${c.icon} ${c.name}</option>`).join("");

      // Pick a deterministic "tip of the day" on first load
      const dayOfYear = Math.floor((now - new Date(now.getFullYear(), 0, 0)) / 86400000);
      const initialTip = BASE_TIPS[dayOfYear % BASE_TIPS.length];
      renderFeatured(initialTip, false);
      updateStats();
      renderTabs();
      renderGrid();

      // Event Listeners
      document.getElementById("themeToggleBtn").addEventListener("click", toggleTheme);
      document.getElementById("randomBtn").addEventListener("click", showRandomTip);
      document.getElementById("randomFooterBtn").addEventListener("click", () => {
        showRandomTip();
        window.scrollTo({ top: 0, behavior: "smooth" });
      });
      document.getElementById("prevBtn").addEventListener("click", () => stepFeatured(-1));
      document.getElementById("nextBtn").addEventListener("click", () => stepFeatured(1));
      document.getElementById("copyFeaturedBtn").addEventListener("click", () => copyText(formatShareText(findTipById(currentFeaturedId))));
      document.getElementById("favFeaturedBtn").addEventListener("click", () => toggleFavorite(currentFeaturedId));
      document.getElementById("cardFeaturedBtn").addEventListener("click", () => openShareModal(findTipById(currentFeaturedId)));
      document.getElementById("exportFavsBtn").addEventListener("click", exportFavorites);
      document.getElementById("copyDevPhoneBtn").addEventListener("click", () => {
        copyText("+249126619924");
        showToast("تم نسخ رقم الواتساب: +249126619924");
      });

      // Search
      const searchInput = document.getElementById("searchInput");
      const clearSearchBtn = document.getElementById("clearSearchBtn");
      searchInput.addEventListener("input", () => {
        searchQuery = searchInput.value;
        clearSearchBtn.classList.toggle("visible", searchQuery.length > 0);
        visibleLimit = PAGE_SIZE;
        renderGrid();
      });
      clearSearchBtn.addEventListener("click", () => {
        searchInput.value = "";
        searchQuery = "";
        clearSearchBtn.classList.remove("visible");
        visibleLimit = PAGE_SIZE;
        renderGrid();
        searchInput.focus();
      });

      // Sort
      document.getElementById("sortSelect").addEventListener("change", (e) => {
        sortMode = e.target.value;
        if (sortMode === "random") shuffledCache = null;
        visibleLimit = PAGE_SIZE;
        renderGrid();
      });

      // Category tabs delegation
      document.getElementById("categoryTabs").addEventListener("click", (e) => {
        const btn = e.target.closest(".tab-btn");
        if (!btn) return;
        activeCategory = btn.dataset.cat;
        visibleLimit = PAGE_SIZE;
        renderTabs();
        renderGrid();
      });

      // Grid actions delegation
      document.getElementById("tipsGrid").addEventListener("click", (e) => {
        const target = e.target.closest("[data-action]");
        if (!target) return;
        const id = Number(target.dataset.id);
        const action = target.dataset.action;
        const tip = findTipById(id);

        if (action === "fav") toggleFavorite(id);
        else if (action === "copy") copyText(formatShareText(tip));
        else if (action === "open") openShareModal(tip);
        else if (action === "delete") {
          customTips = customTips.filter(t => t.id !== id);
          favorites.delete(id);
          saveJson(STORAGE_KEYS.custom, customTips);
          saveJson(STORAGE_KEYS.favs, [...favorites]);
          if (activeCategory === "custom" && customTips.length === 0) activeCategory = "all";
          updateStats();
          renderTabs();
          renderGrid();
          showToast("تم حذف النصيحة");
        }
      });

      // Load more
      document.getElementById("loadMoreBtn").addEventListener("click", () => {
        visibleLimit += PAGE_SIZE;
        renderGrid();
      });

      // Modals
      document.getElementById("openAddModalBtn").addEventListener("click", () => {
        document.getElementById("addModal").classList.add("open");
        document.getElementById("customTipText").focus();
      });

      document.querySelectorAll("[data-close]").forEach(btn => {
        btn.addEventListener("click", () => closeModal(btn.dataset.close));
      });

      document.querySelectorAll(".modal-backdrop").forEach(bd => {
        bd.addEventListener("click", (e) => {
          if (e.target === bd) bd.classList.remove("open");
        });
      });

      document.getElementById("modalCopyBtn").addEventListener("click", () => {
        if (activeModalTip) copyText(formatShareText(activeModalTip));
      });

      document.getElementById("downloadPngBtn").addEventListener("click", () => {
        if (activeModalTip) downloadTipPng(activeModalTip);
      });

      // Add Custom Tip Form
      document.getElementById("addTipForm").addEventListener("submit", (e) => {
        e.preventDefault();
        const text = document.getElementById("customTipText").value.trim();
        const cat = document.getElementById("customTipCategory").value;
        if (text.length < 5) {
          showToast("اكتب نصيحة أطول قليلاً من فضلك!");
          return;
        }
        const all = getAllTips();
        const nextId = all.reduce((m, t) => Math.max(m, t.id), 1000) + 1;
        const newTip = { id: nextId, cat, text, risk: ((nextId * 3 + text.length) % 5) + 1, isCustom: true };
        customTips.push(newTip);
        saveJson(STORAGE_KEYS.custom, customTips);
        document.getElementById("addTipForm").reset();
        closeModal("addModal");
        activeCategory = "custom";
        visibleLimit = PAGE_SIZE;
        updateStats();
        renderTabs();
        renderGrid();
        renderFeatured(newTip, true);
        showToast("أُضيفت نصيحتك إلى موسوعة كافلجين!");
      });

      // Keyboard shortcuts
      document.addEventListener("keydown", (e) => {
        if (e.key === "Escape") {
          closeModal("shareModal");
          closeModal("addModal");
          return;
        }
        const tag = (e.target && e.target.tagName) || "";
        if (tag === "INPUT" || tag === "TEXTAREA" || tag === "SELECT") return;
        if (e.code === "Space" && !document.querySelector(".modal-backdrop.open")) {
          e.preventDefault();
          showRandomTip();
        }
      });

      // Back to top
      const backBtn = document.getElementById("backToTopBtn");
      window.addEventListener("scroll", () => {
        backBtn.classList.toggle("visible", window.scrollY > 420);
      });
      backBtn.addEventListener("click", () => window.scrollTo({ top: 0, behavior: "smooth" }));
    }

    init();
  </script>
__NOSCRIPT_SEO__
</body>
</html>
'''

def build_json_ld(site_url):
    data = {
        "@context": "https://schema.org",
        "@type": "WebSite",
        "name": "نصائح كافلجين للحمقى والمغفلين",
        "description": "موسوعة تضم 1000 نصيحة عربية ساخرة ومضحكة في المال، الحب، العمل، التقنية، الدايت، السوشيال ميديا، الدراسة، الأكل، الصداقة، والحكمة.",
        "inLanguage": "ar",
        "about": [
            {"@type": "Thing", "name": cat["name"]}
            for cat in CATEGORIES
        ]
    }
    if site_url:
        data["url"] = site_url
    return json.dumps(data, ensure_ascii=False, indent=2)

def build_noscript_seo(tips):
    by_cat = {}
    for t in tips:
        by_cat.setdefault(t["cat"], []).append(t["text"])
    sections = []
    for cat in CATEGORIES:
        samples = by_cat.get(cat["id"], [])[:3]
        items_html = "".join(f"<li>{html_lib.escape(s)}</li>" for s in samples)
        sections.append(f"<section><h3>{html_lib.escape(cat['name'])}</h3><ul>{items_html}</ul></section>")
    return (
        "  <noscript>\n"
        "    <div class=\"container\" style=\"padding:24px 20px;\">\n"
        "      <h2>موسوعة نصائح كافلجين للحمقى والمغفلين (1000 نصيحة مضحكة)</h2>\n"
        "      <p>يحتاج هذا الموقع إلى تفعيل JavaScript لتصفح كل النصائح الـ 1000 والبحث والحفظ. هذه عيّنة من أقسام الموسوعة:</p>\n"
        f"      {''.join(sections)}\n"
        "    </div>\n"
        "  </noscript>"
    )

def write_seo_files(site_url):
    today = date.today().isoformat()
    base = site_url.rstrip("/") if site_url else "https://YOUR-SITE-URL"
    robots = (
        "User-agent: *\n"
        "Allow: /\n\n"
        f"Sitemap: {base}/sitemap.xml\n"
    )
    sitemap = (
        '<?xml version="1.0" encoding="UTF-8"?>\n'
        '<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
        "  <url>\n"
        f"    <loc>{base}/</loc>\n"
        f"    <lastmod>{today}</lastmod>\n"
        "    <changefreq>weekly</changefreq>\n"
        "    <priority>1.0</priority>\n"
        "  </url>\n"
        "</urlset>\n"
    )
    with open(OUT_ROBOTS, "w", encoding="utf-8") as f:
        f.write(robots)
    with open(OUT_SITEMAP, "w", encoding="utf-8") as f:
        f.write(sitemap)

def main():
    parser = argparse.ArgumentParser(description="Build the Karflgin Advice static site and SEO files.")
    parser.add_argument("--url", default="", help="Live public site URL (e.g. https://example.netlify.app)")
    parser.add_argument("--gsc-code", default="", help="Google Search Console meta verification content value")
    args = parser.parse_args()

    site_url = args.url.strip()
    if site_url and not site_url.endswith("/"):
        site_url += "/"

    tips = load_tips()
    assert len(tips) == 1000, f"Expected 1000 tips, got {len(tips)}"

    extra_lines = []
    if site_url:
        esc_url = html_lib.escape(site_url, quote=True)
        extra_lines.append(f'  <link rel="canonical" href="{esc_url}" />')
        extra_lines.append(f'  <meta property="og:url" content="{esc_url}" />')
    if args.gsc_code.strip():
        esc_code = html_lib.escape(args.gsc_code.strip(), quote=True)
        extra_lines.append(f'  <meta name="google-site-verification" content="{esc_code}" />')
    extra_lines.append('  <script type="application/ld+json">\n' + build_json_ld(site_url) + '\n  </script>')

    html = (
        HTML_TEMPLATE
        .replace("__SEO_HEAD_EXTRA__", "\n".join(extra_lines))
        .replace("__NOSCRIPT_SEO__", build_noscript_seo(tips))
        .replace("__CATEGORIES_JSON__", json.dumps(CATEGORIES, ensure_ascii=False))
        .replace("__TIPS_JSON__", json.dumps(tips, ensure_ascii=False))
    )
    with open(OUT_HTML, "w", encoding="utf-8") as f:
        f.write(html)

    write_seo_files(site_url)

    size_kb = os.path.getsize(OUT_HTML) / 1024
    print(f"Successfully built {OUT_HTML} with {len(tips)} tips ({size_kb:.1f} KB)")
    print(f"Generated {OUT_ROBOTS} and {OUT_SITEMAP} (base URL: {site_url or 'https://YOUR-SITE-URL/'})")

if __name__ == "__main__":
    main()
