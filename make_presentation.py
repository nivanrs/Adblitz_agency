"""
AdBlitz Agency — Marketing Campaign Presentation
Signal Noir Design Philosophy
Multi-page PDF, 16:9 widescreen
"""

import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
import matplotlib.patches as mpatches
from matplotlib.patches import FancyBboxPatch, Rectangle, FancyArrowPatch
from matplotlib.backends.backend_pdf import PdfPages
import matplotlib.gridspec as gridspec
import matplotlib.patheffects as pe
import numpy as np
import warnings
warnings.filterwarnings('ignore')

# ─── COLOR SYSTEM ───────────────────────────────────────────────────────────────
BG       = '#0B0F1A'
CARD     = '#131B2E'
CARD2    = '#1A2340'
LINE     = '#1E2D4A'

WHITE    = '#FFFFFF'
OFFWHITE = '#E8EDF5'
MUTED    = '#7A8BAA'
DIM      = '#3A4A65'

GOLD     = '#F4B942'
TEAL     = '#00C8C8'
CORAL    = '#FF6B6B'
GREEN    = '#34D399'
PURPLE   = '#A78BFA'
BLUE_LT  = '#60A5FA'

CH_FB    = '#1877F2'
CH_IG    = '#E1306C'
CH_GA    = '#2BAD60'
CH_TT    = '#8B93A0'

PAGE_W, PAGE_H = 13.33, 7.5

# ─── DATA ───────────────────────────────────────────────────────────────────────
channels   = ['Facebook', 'Instagram', 'Google Ads', 'TikTok']
ch_colors  = [CH_FB, CH_IG, CH_GA, CH_TT]
roas_vals  = [15.88, 15.58, 10.96, 5.97]
spend_jt   = [588, 401, 4004, 206]
rev_jt     = [9300, 6300, 44200, 1200]
ctr_pct    = [3.05, 2.57, 6.69, 1.97]
cvr_pct    = [4.95, 4.38, 7.40, 1.63]
cpa_k      = [30.275, 27.755, 68.063, 53.551]  # in ribu

months     = ['Jan','Feb','Mar','Apr','Mei','Jun','Jul','Agu','Sep','Okt','Nov','Des','Jan']
month_yr   = ['\'25']*12 + ['\'26']
m_roas     = [13.77, 12.32, 13.12, 11.31, 13.48, 13.40, 9.58, 10.38, 10.04, 10.12, 11.25, 11.11, 11.86]
m_spend    = [339, 403, 502, 362, 442, 377, 407, 332, 545, 234, 343, 412, 482]

OUT = '/Users/nivanrs/Library/Mobile Documents/com~apple~CloudDocs/code/ngabuburit_data/Adblitz_agency/adblitz_presentation.pdf'


# ─── HELPER FUNCTIONS ───────────────────────────────────────────────────────────

def new_slide():
    fig = plt.figure(figsize=(PAGE_W, PAGE_H), facecolor=BG)
    return fig

def fill_bg(fig):
    fig.patch.set_facecolor(BG)

def clear_ax(ax):
    ax.set_facecolor(BG)
    ax.set_xticks([])
    ax.set_yticks([])
    for spine in ax.spines.values():
        spine.set_visible(False)

def card(fig, x, y, w, h, color=CARD, alpha=1.0, radius=0.02):
    """Draw a rounded rect card on figure coords (0-1)."""
    ax_c = fig.add_axes([x, y, w, h])
    ax_c.set_facecolor(color)
    ax_c.set_alpha(alpha)
    for sp in ax_c.spines.values():
        sp.set_visible(False)
    ax_c.set_xticks([])
    ax_c.set_yticks([])
    return ax_c

def hline(fig, x0, x1, y, color=LINE, lw=0.7):
    fig.add_artist(plt.Line2D([x0, x1], [y, y],
                               transform=fig.transFigure,
                               color=color, linewidth=lw, zorder=10))

def label(fig, x, y, txt, size=8, color=MUTED, ha='left', va='center',
          weight='normal', family='Helvetica Neue', alpha=1.0):
    fig.text(x, y, txt, fontsize=size, color=color, ha=ha, va=va,
             fontweight=weight, fontfamily=family, alpha=alpha)


# ─── SLIDE 1: COVER ─────────────────────────────────────────────────────────────

def slide_cover(pdf):
    fig = new_slide()

    # Background noise grid — very faint
    ax_g = fig.add_axes([0, 0, 1, 1])
    clear_ax(ax_g)
    for i in np.arange(0, 1.01, 0.04):
        ax_g.axhline(i, color=LINE, lw=0.3, alpha=0.4)
        ax_g.axvline(i, color=LINE, lw=0.3, alpha=0.4)
    ax_g.set_xlim(0, 1)
    ax_g.set_ylim(0, 1)
    ax_g.set_zorder(0)

    # Left accent bar
    left_bar = fig.add_axes([0.0, 0.0, 0.006, 1.0])
    left_bar.set_facecolor(TEAL)
    for sp in left_bar.spines.values(): sp.set_visible(False)
    left_bar.set_xticks([]); left_bar.set_yticks([])

    # Right decorative data column
    ax_r = fig.add_axes([0.74, 0.0, 0.26, 1.0])
    ax_r.set_facecolor(CARD)
    for sp in ax_r.spines.values(): sp.set_visible(False)
    ax_r.set_xticks([]); ax_r.set_yticks([])

    # Decorative ROAS bars on right panel — bars scaled to 0.68 width max
    bar_data = [('Facebook', CH_FB, 15.88), ('Instagram', CH_IG, 15.58),
                ('Google Ads', CH_GA, 10.96), ('TikTok', CH_TT, 5.97)]
    max_roas = 16.0
    for idx, (ch, col, rv) in enumerate(bar_data):
        by = 0.72 - idx * 0.145
        bw = rv / max_roas * 0.65
        b = FancyBboxPatch((0.06, by), bw, 0.065,
                           boxstyle='round,pad=0.005',
                           facecolor=col, alpha=0.85, zorder=3)
        ax_r.add_patch(b)
        ax_r.text(0.06, by + 0.032, ch,
                  color=WHITE, fontsize=7.5, va='center',
                  fontfamily='Helvetica Neue', alpha=0.95)
        ax_r.text(0.93, by + 0.032, f'{rv}×',
                  color=WHITE, fontsize=9, va='center', ha='right',
                  fontfamily='Helvetica Neue', fontweight='bold')

    ax_r.text(0.5, 0.93, 'R O A S', color=MUTED, fontsize=8,
              ha='center', fontfamily='Helvetica Neue', transform=ax_r.transAxes)
    ax_r.text(0.5, 0.88, 'by channel', color=DIM, fontsize=6.5,
              ha='center', fontfamily='Helvetica Neue', transform=ax_r.transAxes)

    ax_r.set_xlim(0, 1); ax_r.set_ylim(0, 1)

    # Vertical separator line
    hline(fig, 0.74, 0.74, 0.0)
    hline(fig, 0.74, 0.74, 1.0)
    fig.add_artist(plt.Line2D([0.74, 0.74], [0, 1],
                               transform=fig.transFigure,
                               color=LINE, linewidth=0.8))

    # Main content area
    # Agency label
    fig.text(0.06, 0.88, 'A D B L I T Z     A G E N C Y', fontsize=9, color=TEAL,
             fontfamily='Helvetica Neue', fontweight='bold')

    # Thin separator
    hline(fig, 0.06, 0.70, 0.845)

    # Title
    fig.text(0.06, 0.72, 'Marketing', fontsize=52, color=WHITE,
             fontfamily='Futura', fontweight='bold', va='top')
    fig.text(0.06, 0.545, 'Campaign', fontsize=52, color=WHITE,
             fontfamily='Futura', fontweight='bold', va='top')
    fig.text(0.06, 0.37, 'Analysis', fontsize=52, color=TEAL,
             fontfamily='Futura', fontweight='bold', va='top')

    # Subtitle
    fig.text(0.06, 0.245, 'Performance Report  ·  Jan 2025 – Feb 2026',
             fontsize=11, color=MUTED, fontfamily='Helvetica Neue', va='top')

    # Bottom bar
    bottom = fig.add_axes([0.0, 0.0, 1.0, 0.075])
    bottom.set_facecolor(CARD)
    for sp in bottom.spines.values(): sp.set_visible(False)
    bottom.set_xticks([]); bottom.set_yticks([])

    fig.text(0.06, 0.038, 'windata.id', fontsize=8.5, color=MUTED,
             fontfamily='Helvetica Neue', va='center')
    fig.text(0.5, 0.038, 'Performance Marketing Tracker  ·  AdBlitz Agency',
             fontsize=8, color=DIM, fontfamily='Helvetica Neue',
             ha='center', va='center')
    fig.text(0.955, 0.038, '01', fontsize=8, color=DIM,
             fontfamily='Helvetica Neue', ha='right', va='center')

    plt.tight_layout(pad=0)
    pdf.savefig(fig, facecolor=BG, bbox_inches='tight', pad_inches=0)
    plt.close(fig)
    print("Slide 1 done")


# ─── SLIDE 2: EXECUTIVE SUMMARY ─────────────────────────────────────────────────

def slide_executive(pdf):
    fig = new_slide()

    ax_bg = fig.add_axes([0, 0, 1, 1])
    clear_ax(ax_bg)
    ax_bg.set_zorder(0)

    # Left accent
    left_bar = fig.add_axes([0.0, 0.0, 0.005, 1.0])
    left_bar.set_facecolor(GOLD)
    for sp in left_bar.spines.values(): sp.set_visible(False)
    left_bar.set_xticks([]); left_bar.set_yticks([])

    # Header
    fig.text(0.06, 0.905, 'EXECUTIVE SUMMARY', fontsize=8.5, color=GOLD,
             fontfamily='Helvetica Neue', fontweight='bold')
    hline(fig, 0.06, 0.95, 0.875)
    fig.text(0.06, 0.845, 'Overall portfolio performance · 1,000 campaigns · Jan 2025 – Feb 2026',
             fontsize=9.5, color=MUTED, fontfamily='Helvetica Neue')

    # ── KPI CARDS (top row) ──
    kpis = [
        ('TOTAL REVENUE', 'Rp 61.0 M', 'Rp 60,996,610,679', GREEN),
        ('TOTAL SPEND', 'Rp 5.23 M', 'Rp 5,225,951,852', BLUE_LT),
        ('OVERALL ROAS', '11.67×', 'Rp 11.67 per Rp 1 spent', GOLD),
        ('TOTAL PROFIT', 'Rp 55.8 M', 'Net Rp 55,770,658,827', TEAL),
        ('CAMPAIGNS', '1,000', 'Across 4 channels', PURPLE),
    ]

    card_w = 0.162
    gap    = 0.01
    x0     = 0.055
    cy     = 0.46
    ch_    = 0.30

    for i, (title, big, sub, accent) in enumerate(kpis):
        cx = x0 + i * (card_w + gap)
        ax_c = fig.add_axes([cx, cy, card_w, ch_])
        ax_c.set_facecolor(CARD)
        for sp in ax_c.spines.values(): sp.set_visible(False)
        ax_c.set_xticks([]); ax_c.set_yticks([])

        # Accent top bar
        ax_c.add_patch(Rectangle((0, 0.94), 1, 0.06,
                                   facecolor=accent, alpha=0.9, zorder=5))

        ax_c.text(0.5, 0.72, title, ha='center', va='center',
                  fontsize=6.5, color=MUTED, fontfamily='Helvetica Neue',
                  transform=ax_c.transAxes)
        ax_c.text(0.5, 0.44, big, ha='center', va='center',
                  fontsize=16.5, color=WHITE, fontfamily='Futura',
                  fontweight='bold', transform=ax_c.transAxes)
        ax_c.text(0.5, 0.16, sub, ha='center', va='center',
                  fontsize=5.8, color=MUTED, fontfamily='Helvetica Neue',
                  transform=ax_c.transAxes)

        ax_c.set_xlim(0, 1); ax_c.set_ylim(0, 1)

    # ── INSIGHT BOX (bottom) ──
    ax_ins = fig.add_axes([0.055, 0.10, 0.89, 0.30])
    ax_ins.set_facecolor(CARD2)
    for sp in ax_ins.spines.values(): sp.set_visible(False)
    ax_ins.set_xticks([]); ax_ins.set_yticks([])

    insights = [
        (TEAL,  'PORTFOLIO STATUS',
                'Highly profitable.\nEvery Rp 1 invested\nreturns Rp 11.67.\nBenchmark: 3× already good.'),
        (CH_FB, 'BEST PERFORMERS',
                'Facebook (15.88×) &\nInstagram (15.58×) lead.\nLowest CPA: Rp 27–30K.\nHighest efficiency duo.'),
        (CH_GA, 'VOLUME ENGINE',
                'Google Ads: 72% of\nrevenue, 77% of spend.\nHighest CTR (6.7%) &\nCVR (7.4%). Optimise CPA.'),
        (CORAL, 'ALERT: TIKTOK',
                'ROAS 5.97× — lowest.\nBelow portfolio average.\nCVR only 1.63%.\nReview creative & targeting.'),
    ]

    for i, (col, head, body) in enumerate(insights):
        bx = 0.015 + i * 0.245
        # Background column
        ax_ins.add_patch(Rectangle((bx, 0.0), 0.235, 1.0,
                                    facecolor=col, alpha=0.05))
        # Left accent line
        ax_ins.add_patch(Rectangle((bx, 0.0), 0.006, 1.0, facecolor=col, alpha=0.9))
        ax_ins.text(bx + 0.016, 0.82, head,
                    color=col, fontsize=7.5, fontweight='bold',
                    fontfamily='Helvetica Neue', va='top')
        ax_ins.text(bx + 0.016, 0.66, body,
                    color=OFFWHITE, fontsize=7.5, fontfamily='Helvetica Neue',
                    va='top', linespacing=1.6)

    ax_ins.set_xlim(0, 1); ax_ins.set_ylim(0, 1)

    # Footer
    hline(fig, 0.055, 0.95, 0.075)
    fig.text(0.06, 0.042, 'windata.id  ·  AdBlitz Agency', fontsize=7.5,
             color=DIM, fontfamily='Helvetica Neue')
    fig.text(0.95, 0.042, '02', fontsize=7.5, color=DIM,
             fontfamily='Helvetica Neue', ha='right')

    pdf.savefig(fig, facecolor=BG, bbox_inches='tight', pad_inches=0)
    plt.close(fig)
    print("Slide 2 done")


# ─── SLIDE 3: CHANNEL ROAS ───────────────────────────────────────────────────────

def slide_channel_roas(pdf):
    fig = new_slide()

    # Left accent
    la = fig.add_axes([0.0, 0.0, 0.005, 1.0])
    la.set_facecolor(CH_FB)
    for sp in la.spines.values(): sp.set_visible(False)
    la.set_xticks([]); la.set_yticks([])

    # Header
    fig.text(0.06, 0.905, 'ROAS COMPARISON', fontsize=8.5, color=BLUE_LT,
             fontfamily='Helvetica Neue', fontweight='bold')
    hline(fig, 0.06, 0.95, 0.875)
    fig.text(0.06, 0.845, 'Return on Ad Spend per channel  ·  Revenue ÷ Spend',
             fontsize=9.5, color=MUTED, fontfamily='Helvetica Neue')

    # ── Main ROAS bar chart ──
    ax = fig.add_axes([0.06, 0.16, 0.54, 0.635])
    ax.set_facecolor(CARD)
    for sp in ax.spines.values(): sp.set_visible(False)

    y_pos = np.arange(len(channels))
    bars = ax.barh(y_pos, roas_vals, color=ch_colors, height=0.55,
                   alpha=0.92, zorder=3)

    # Benchmark line
    ax.axvline(x=3, color=CORAL, linestyle='--', linewidth=1.0,
               alpha=0.7, zorder=4, label='Benchmark 3×')
    ax.axvline(x=11.67, color=GOLD, linestyle=':', linewidth=1.2,
               alpha=0.8, zorder=4, label='Portfolio avg 11.67×')

    # Value labels
    for i, (bar, rv) in enumerate(zip(bars, roas_vals)):
        ax.text(rv + 0.3, i, f'{rv}×', va='center', color=WHITE,
                fontsize=13, fontfamily='Futura', fontweight='bold')

    ax.set_yticks(y_pos)
    ax.set_yticklabels(channels, fontsize=10, color=OFFWHITE,
                       fontfamily='Helvetica Neue')
    ax.tick_params(axis='x', colors=DIM, labelsize=8)
    ax.set_xlim(0, 20)
    ax.set_xlabel('ROAS (×)', color=MUTED, fontsize=8, fontfamily='Helvetica Neue')
    ax.xaxis.label.set_color(MUTED)
    ax.tick_params(axis='x', colors=MUTED)
    ax.set_facecolor(CARD)
    ax.grid(axis='x', color=LINE, linewidth=0.5, alpha=0.8, zorder=0)

    # Benchmark labels inside chart, anchored to bar area
    ax.text(3.3, 2.75, 'benchmark\n3×', color=CORAL, fontsize=6.5,
            fontfamily='Helvetica Neue', va='bottom', alpha=0.85, linespacing=1.2)
    ax.text(11.82, 2.75, 'portfolio\navg 11.67×', color=GOLD, fontsize=6.5,
            fontfamily='Helvetica Neue', va='bottom', alpha=0.85, linespacing=1.2)

    # ── Side metric cards ──
    side_data = [
        ('CTR', ctr_pct, '%', 'Click-Through Rate'),
        ('CVR', cvr_pct, '%', 'Conversion Rate'),
        ('CPA', cpa_k,   'K', 'Cost per Acquisition (Rp)'),
    ]

    for row, (metric, vals, unit, desc) in enumerate(side_data):
        ry = 0.74 - row * 0.195
        ax_s = fig.add_axes([0.635, ry, 0.33, 0.165])
        ax_s.set_facecolor(CARD)
        for sp in ax_s.spines.values(): sp.set_visible(False)
        ax_s.set_xticks([]); ax_s.set_yticks([])

        ax_s.text(0.04, 0.82, metric, color=OFFWHITE, fontsize=8.5,
                  fontweight='bold', fontfamily='Futura',
                  transform=ax_s.transAxes)
        ax_s.text(0.96, 0.82, desc, color=MUTED, fontsize=6.5,
                  fontfamily='Helvetica Neue', ha='right',
                  transform=ax_s.transAxes)

        bar_max = max(vals) * 1.15
        for ci, (v, col) in enumerate(zip(vals, ch_colors)):
            bx = 0.04 + ci * 0.245
            bh = (v / bar_max) * 0.55
            by = 0.06
            ax_s.add_patch(Rectangle((bx, by), 0.18, bh,
                                      facecolor=col, alpha=0.85))
            fmt = f'{v:.1f}{unit}' if unit != 'K' else f'{v:.0f}K'
            ax_s.text(bx + 0.09, by + bh + 0.04, fmt,
                      ha='center', va='bottom', color=WHITE,
                      fontsize=6.5, fontfamily='Helvetica Neue',
                      transform=ax_s.transAxes)
            ax_s.text(bx + 0.09, 0.0, channels[ci][:2],
                      ha='center', va='bottom', color=MUTED,
                      fontsize=5.5, fontfamily='Helvetica Neue',
                      transform=ax_s.transAxes)

        ax_s.set_xlim(0, 1); ax_s.set_ylim(0, 1)

    # Footer
    hline(fig, 0.055, 0.95, 0.075)
    fig.text(0.06, 0.042, 'windata.id  ·  AdBlitz Agency', fontsize=7.5,
             color=DIM, fontfamily='Helvetica Neue')
    fig.text(0.95, 0.042, '03', fontsize=7.5, color=DIM,
             fontfamily='Helvetica Neue', ha='right')

    pdf.savefig(fig, facecolor=BG, bbox_inches='tight', pad_inches=0)
    plt.close(fig)
    print("Slide 3 done")


# ─── SLIDE 4: SPEND vs REVENUE ───────────────────────────────────────────────────

def slide_spend_revenue(pdf):
    fig = new_slide()

    la = fig.add_axes([0.0, 0.0, 0.005, 1.0])
    la.set_facecolor(CH_GA)
    for sp in la.spines.values(): sp.set_visible(False)
    la.set_xticks([]); la.set_yticks([])

    fig.text(0.06, 0.905, 'BUDGET DISTRIBUTION', fontsize=8.5, color=GREEN,
             fontfamily='Helvetica Neue', fontweight='bold')
    hline(fig, 0.06, 0.95, 0.875)
    fig.text(0.06, 0.845, 'Spend vs Revenue allocation across channels  ·  Rp Miliar',
             fontsize=9.5, color=MUTED, fontfamily='Helvetica Neue')

    # ── Grouped bar chart ──
    ax = fig.add_axes([0.06, 0.175, 0.56, 0.625])
    ax.set_facecolor(CARD)
    for sp in ax.spines.values(): sp.set_visible(False)

    x = np.arange(len(channels))
    w = 0.38
    spend_m = [s/1000 for s in spend_jt]   # to Miliar
    rev_m   = [r/1000 for r in rev_jt]

    b1 = ax.bar(x - w/2, spend_m, width=w, color=CORAL, alpha=0.85,
                label='Spend', zorder=3)
    b2 = ax.bar(x + w/2, rev_m,   width=w, color=GREEN, alpha=0.85,
                label='Revenue', zorder=3)

    for bar in b1:
        h = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2, h + 0.3,
                f'{h:.1f}', ha='center', va='bottom', fontsize=8,
                color=CORAL, fontfamily='Helvetica Neue')
    for bar in b2:
        h = bar.get_height()
        ax.text(bar.get_x() + bar.get_width()/2, h + 0.3,
                f'{h:.1f}', ha='center', va='bottom', fontsize=8,
                color=GREEN, fontfamily='Helvetica Neue')

    ax.set_xticks(x)
    ax.set_xticklabels(channels, fontsize=9.5, color=OFFWHITE,
                       fontfamily='Helvetica Neue')
    ax.tick_params(axis='y', colors=MUTED, labelsize=8)
    ax.set_ylabel('Rp Miliar', color=MUTED, fontsize=8,
                  fontfamily='Helvetica Neue')
    ax.grid(axis='y', color=LINE, linewidth=0.5, alpha=0.7, zorder=0)
    ax.set_facecolor(CARD)
    ax.legend(fontsize=8, facecolor=CARD2, edgecolor=LINE,
              labelcolor=OFFWHITE, framealpha=0.9)

    # ── Efficiency ratio cards (right) ──
    ratios = [(ch, rv/sp, col)
              for ch, rv, sp, col in zip(channels, rev_m, spend_m, ch_colors)]
    ratios_sorted = sorted(ratios, key=lambda x: -x[1])

    ax_r = fig.add_axes([0.655, 0.175, 0.30, 0.625])
    ax_r.set_facecolor(CARD)
    for sp in ax_r.spines.values(): sp.set_visible(False)
    ax_r.set_xticks([]); ax_r.set_yticks([])

    ax_r.text(0.5, 0.95, 'REVENUE MULTIPLIER', ha='center',
              color=MUTED, fontsize=7.5, fontfamily='Helvetica Neue',
              transform=ax_r.transAxes)
    ax_r.text(0.5, 0.88, 'Rp earned per Rp 1 spent', ha='center',
              color=DIM, fontsize=6.5, fontfamily='Helvetica Neue',
              transform=ax_r.transAxes)

    for i, (ch, mult, col) in enumerate(ratios_sorted):
        iy = 0.72 - i * 0.195
        # Background row
        ax_r.add_patch(Rectangle((0.03, iy-0.02), 0.94, 0.155,
                                   facecolor=CARD2, alpha=0.6))
        # Color accent bar
        bar_w = (mult / 20.0) * 0.90
        ax_r.add_patch(Rectangle((0.03, iy-0.02), bar_w, 0.025,
                                   facecolor=col, alpha=0.7))
        ax_r.text(0.06, iy + 0.075, ch, color=OFFWHITE, fontsize=8.5,
                  fontfamily='Helvetica Neue', transform=ax_r.transAxes,
                  va='center')
        ax_r.text(0.94, iy + 0.075, f'{mult:.1f}×', color=col,
                  fontsize=13, fontfamily='Futura', fontweight='bold',
                  ha='right', transform=ax_r.transAxes, va='center')

    ax_r.set_xlim(0, 1); ax_r.set_ylim(0, 1)

    # Footer
    hline(fig, 0.055, 0.95, 0.075)
    fig.text(0.06, 0.042, 'windata.id  ·  AdBlitz Agency', fontsize=7.5,
             color=DIM, fontfamily='Helvetica Neue')
    fig.text(0.95, 0.042, '04', fontsize=7.5, color=DIM,
             fontfamily='Helvetica Neue', ha='right')

    pdf.savefig(fig, facecolor=BG, bbox_inches='tight', pad_inches=0)
    plt.close(fig)
    print("Slide 4 done")


# ─── SLIDE 5: MONTHLY TREND ──────────────────────────────────────────────────────

def slide_monthly(pdf):
    fig = new_slide()

    la = fig.add_axes([0.0, 0.0, 0.005, 1.0])
    la.set_facecolor(TEAL)
    for sp in la.spines.values(): sp.set_visible(False)
    la.set_xticks([]); la.set_yticks([])

    fig.text(0.06, 0.905, 'MONTHLY ROAS TREND', fontsize=8.5, color=TEAL,
             fontfamily='Helvetica Neue', fontweight='bold')
    hline(fig, 0.06, 0.95, 0.875)
    fig.text(0.06, 0.845, 'ROAS trajectory vs spend volume  ·  Jan 2025 – Jan 2026',
             fontsize=9.5, color=MUTED, fontfamily='Helvetica Neue')

    ax = fig.add_axes([0.06, 0.155, 0.855, 0.64])
    ax.set_facecolor(CARD)
    for sp in ax.spines.values(): sp.set_visible(False)

    x = np.arange(len(months))

    # Spend bars (left axis)
    ax2 = ax.twinx()
    ax2.set_facecolor('none')
    for sp in ax2.spines.values(): sp.set_visible(False)
    ax2.bar(x, m_spend, color=BLUE_LT, alpha=0.22, zorder=1, width=0.7,
            label='Monthly Spend (Rp Juta)')
    ax2.set_ylabel('Spend (Rp Juta)', color=BLUE_LT, fontsize=7.5,
                   fontfamily='Helvetica Neue')
    ax2.tick_params(axis='y', colors=BLUE_LT, labelsize=7.5)
    ax2.set_ylim(0, max(m_spend) * 2.8)

    # Dip zone highlight
    ax.axvspan(6, 9.5, facecolor=CORAL, alpha=0.06, zorder=0)
    ax.text(7.7, 14.8, 'ROAS dip\nJul–Oct 2025', color=CORAL,
            fontsize=7.5, ha='center', fontfamily='Helvetica Neue',
            va='top', alpha=0.85)

    # Avg ROAS line
    avg_roas = 11.67
    ax.axhline(avg_roas, color=GOLD, linestyle=':', linewidth=1.2,
               alpha=0.8, zorder=3)
    ax.text(12.5, avg_roas + 0.1, f'Avg {avg_roas}×',
            color=GOLD, fontsize=7.5, fontfamily='Helvetica Neue', va='bottom')

    # ROAS line
    ax.plot(x, m_roas, color=TEAL, linewidth=2.0, zorder=4,
            solid_capstyle='round')
    ax.fill_between(x, m_roas, alpha=0.08, color=TEAL, zorder=2)

    # Dots
    ax.scatter(x, m_roas, color=TEAL, s=40, zorder=5, edgecolors=BG, linewidths=1)

    # Highlight top & bottom
    top_i = m_roas.index(max(m_roas))
    bot_i = m_roas.index(min(m_roas))
    ax.scatter(top_i, m_roas[top_i], color=GREEN, s=80, zorder=6,
               edgecolors=BG, linewidths=1.5)
    ax.scatter(bot_i, m_roas[bot_i], color=CORAL, s=80, zorder=6,
               edgecolors=BG, linewidths=1.5)
    ax.text(top_i, m_roas[top_i] + 0.4, f'{m_roas[top_i]:.2f}×',
            ha='center', color=GREEN, fontsize=8, fontfamily='Helvetica Neue',
            fontweight='bold')
    ax.text(bot_i, m_roas[bot_i] - 0.7, f'{m_roas[bot_i]:.2f}×',
            ha='center', color=CORAL, fontsize=8, fontfamily='Helvetica Neue',
            fontweight='bold')

    # X axis
    xlabels = [f"{m}\n{y}" for m, y in zip(months, month_yr)]
    ax.set_xticks(x)
    ax.set_xticklabels(xlabels, fontsize=7.5, color=MUTED,
                       fontfamily='Helvetica Neue')
    ax.set_ylabel('ROAS (×)', color=TEAL, fontsize=8,
                  fontfamily='Helvetica Neue')
    ax.tick_params(axis='y', colors=TEAL, labelsize=8)
    ax.set_ylim(7, 16)
    ax.set_xlim(-0.5, len(months) - 0.5)
    ax.grid(axis='y', color=LINE, linewidth=0.5, alpha=0.6, zorder=0)

    # Footer
    hline(fig, 0.055, 0.95, 0.075)
    fig.text(0.06, 0.042, 'windata.id  ·  AdBlitz Agency', fontsize=7.5,
             color=DIM, fontfamily='Helvetica Neue')
    fig.text(0.95, 0.042, '05', fontsize=7.5, color=DIM,
             fontfamily='Helvetica Neue', ha='right')

    pdf.savefig(fig, facecolor=BG, bbox_inches='tight', pad_inches=0)
    plt.close(fig)
    print("Slide 5 done")


# ─── SLIDE 6: DATA QUALITY ───────────────────────────────────────────────────────

def slide_data_quality(pdf):
    fig = new_slide()

    la = fig.add_axes([0.0, 0.0, 0.005, 1.0])
    la.set_facecolor(CORAL)
    for sp in la.spines.values(): sp.set_visible(False)
    la.set_xticks([]); la.set_yticks([])

    fig.text(0.06, 0.905, 'DATA QUALITY AUDIT', fontsize=8.5, color=CORAL,
             fontfamily='Helvetica Neue', fontweight='bold')
    hline(fig, 0.06, 0.95, 0.875)
    fig.text(0.06, 0.845, 'Anomaly detection results before cleaning  ·  1,000 raw records',
             fontsize=9.5, color=MUTED, fontfamily='Helvetica Neue')

    # ── Anomaly summary cards ──
    anomalies = [
        ('NEGATIVE VALUES', '10', 'Illogical negative spend/revenue\nIncl. CMP_0477, CMP_0779', CORAL),
        ('ZERO TRANSACTIONS', '15', 'Spend=0 or Revenue=0\nWith active campaign records', GOLD),
        ('DUPLICATES', '12', 'Exact row duplicates\nSame CampaignID + all fields', PURPLE),
        ('FUTURE DATES', '5', 'Dates outside analysis period\n2026-03-31 cutoff exceeded', BLUE_LT),
    ]

    acard_w = 0.198
    acard_h = 0.40
    ax0     = 0.055
    ay      = 0.37

    for i, (title, count, desc, col) in enumerate(anomalies):
        acx = ax0 + i * (acard_w + 0.012)
        ax_a = fig.add_axes([acx, ay, acard_w, acard_h])
        ax_a.set_facecolor(CARD)
        for sp in ax_a.spines.values(): sp.set_visible(False)
        ax_a.set_xticks([]); ax_a.set_yticks([])

        # Side accent
        ax_a.add_patch(Rectangle((0, 0), 0.025, 1, facecolor=col, alpha=0.8))

        ax_a.text(0.5, 0.82, title, ha='center', color=MUTED, fontsize=7,
                  fontfamily='Helvetica Neue', transform=ax_a.transAxes)
        ax_a.text(0.55, 0.50, count, ha='center', color=col, fontsize=36,
                  fontfamily='Futura', fontweight='bold',
                  transform=ax_a.transAxes)
        ax_a.text(0.55, 0.18, desc, ha='center', color=MUTED, fontsize=7,
                  fontfamily='Helvetica Neue', transform=ax_a.transAxes,
                  va='center', linespacing=1.4)

        ax_a.set_xlim(0, 1); ax_a.set_ylim(0, 1)

    # ── Total removed ──
    ax_tot = fig.add_axes([0.055, 0.235, 0.89, 0.11])
    ax_tot.set_facecolor(CARD2)
    for sp in ax_tot.spines.values(): sp.set_visible(False)
    ax_tot.set_xticks([]); ax_tot.set_yticks([])
    ax_tot.text(0.03, 0.5, 'TOTAL ANOMALIES FLAGGED:', color=MUTED,
                fontsize=9, fontfamily='Helvetica Neue', va='center',
                transform=ax_tot.transAxes)
    ax_tot.text(0.32, 0.5, '42 records', color=CORAL,
                fontsize=14, fontfamily='Futura', fontweight='bold',
                va='center', transform=ax_tot.transAxes)
    ax_tot.text(0.50, 0.5, ' //  Dataset cleaned to', color=MUTED,
                fontsize=9, fontfamily='Helvetica Neue', va='center',
                transform=ax_tot.transAxes)
    ax_tot.text(0.70, 0.5, '958 clean records', color=GREEN,
                fontsize=14, fontfamily='Futura', fontweight='bold',
                va='center', transform=ax_tot.transAxes)
    ax_tot.set_xlim(0, 1); ax_tot.set_ylim(0, 1)

    # ── Top/Bottom campaigns ──
    ax_tb = fig.add_axes([0.055, 0.095, 0.89, 0.115])
    ax_tb.set_facecolor(CARD)
    for sp in ax_tb.spines.values(): sp.set_visible(False)
    ax_tb.set_xticks([]); ax_tb.set_yticks([])

    tops = [('CMP_0753', 'Instagram', '89.3×'), ('CMP_0911', 'Facebook', '83.5×'),
            ('CMP_0354', 'Facebook', '76.1×')]
    bots = [('CMP_0140', 'Facebook', '-7.70×'), ('CMP_0470', 'TikTok', '-3.72×'),
            ('CMP_0779', 'TikTok', '-1.71×')]

    ax_tb.text(0.02, 0.82, 'TOP ROAS', color=GREEN, fontsize=7,
               fontweight='bold', fontfamily='Helvetica Neue',
               transform=ax_tb.transAxes)
    for i, (cid, ch, rv) in enumerate(tops):
        tx = 0.02 + i * 0.16
        ax_tb.text(tx, 0.42, cid, color=OFFWHITE, fontsize=7.5,
                   fontfamily='Helvetica Neue', transform=ax_tb.transAxes)
        ax_tb.text(tx, 0.12, f'{ch}  {rv}', color=GREEN, fontsize=7,
                   fontfamily='Helvetica Neue', transform=ax_tb.transAxes)

    ax_tb.add_patch(Rectangle((0.50, 0.0), 0.005, 1.0, facecolor=LINE))
    ax_tb.text(0.52, 0.82, 'BOTTOM ROAS', color=CORAL, fontsize=7,
               fontweight='bold', fontfamily='Helvetica Neue',
               transform=ax_tb.transAxes)
    for i, (cid, ch, rv) in enumerate(bots):
        tx = 0.52 + i * 0.16
        ax_tb.text(tx, 0.42, cid, color=OFFWHITE, fontsize=7.5,
                   fontfamily='Helvetica Neue', transform=ax_tb.transAxes)
        ax_tb.text(tx, 0.12, f'{ch}  {rv}', color=CORAL, fontsize=7,
                   fontfamily='Helvetica Neue', transform=ax_tb.transAxes)

    ax_tb.set_xlim(0, 1); ax_tb.set_ylim(0, 1)

    # Footer
    hline(fig, 0.055, 0.95, 0.068)
    fig.text(0.06, 0.035, 'windata.id  ·  AdBlitz Agency', fontsize=7.5,
             color=DIM, fontfamily='Helvetica Neue')
    fig.text(0.95, 0.035, '06', fontsize=7.5, color=DIM,
             fontfamily='Helvetica Neue', ha='right')

    pdf.savefig(fig, facecolor=BG, bbox_inches='tight', pad_inches=0)
    plt.close(fig)
    print("Slide 6 done")


# ─── SLIDE 7: RECOMMENDATIONS ───────────────────────────────────────────────────

def slide_recommendations(pdf):
    fig = new_slide()

    la = fig.add_axes([0.0, 0.0, 0.005, 1.0])
    la.set_facecolor(GREEN)
    for sp in la.spines.values(): sp.set_visible(False)
    la.set_xticks([]); la.set_yticks([])

    fig.text(0.06, 0.905, 'STRATEGIC RECOMMENDATIONS', fontsize=8.5, color=GREEN,
             fontfamily='Helvetica Neue', fontweight='bold')
    hline(fig, 0.06, 0.95, 0.875)
    fig.text(0.06, 0.845, 'Budget allocation priorities based on ROAS & efficiency analysis',
             fontsize=9.5, color=MUTED, fontfamily='Helvetica Neue')

    # ── Priority tiers ──
    tiers = [
        {
            'label': '01', 'priority': 'SCALE UP', 'color': GREEN,
            'channels': ['Facebook', 'Instagram'],
            'ch_cols': [CH_FB, CH_IG],
            'roas': ['15.88×', '15.58×'],
            'action': 'Increase budget allocation. Highest ROAS in portfolio.\nCheapest CPA (Rp 27–30K). Proven efficiency at scale.',
            'badge': 'PRIORITY 1',
        },
        {
            'label': '02', 'priority': 'OPTIMISE', 'color': GOLD,
            'channels': ['Google Ads'],
            'ch_cols': [CH_GA],
            'roas': ['10.96×'],
            'action': 'Maintain volume, reduce CPA (currently Rp 68K).\nDrives 72% of revenue — audit high-spend low-convert campaigns.',
            'badge': 'PRIORITY 2',
        },
        {
            'label': '03', 'priority': 'REVIEW', 'color': CORAL,
            'channels': ['TikTok'],
            'ch_cols': [CH_TT],
            'roas': ['5.97×'],
            'action': 'ROAS well below portfolio average. Audit creative strategy\nand audience targeting before next budget cycle.',
            'badge': 'PRIORITY 3',
        },
    ]

    tier_w = 0.274
    tier_h = 0.58
    tx0    = 0.055

    for i, t in enumerate(tiers):
        tcx = tx0 + i * (tier_w + 0.018)
        ax_t = fig.add_axes([tcx, 0.20, tier_w, tier_h])
        ax_t.set_facecolor(CARD)
        for sp in ax_t.spines.values(): sp.set_visible(False)
        ax_t.set_xticks([]); ax_t.set_yticks([])

        # Top accent bar
        ax_t.add_patch(Rectangle((0, 0.94), 1, 0.06, facecolor=t['color'], alpha=0.9))

        # Badge
        ax_t.text(0.97, 0.97, t['badge'], ha='right', va='center',
                  color=BG, fontsize=6.5, fontfamily='Helvetica Neue',
                  fontweight='bold', transform=ax_t.transAxes)

        # Big number
        ax_t.text(0.07, 0.84, t['label'], color=t['color'],
                  fontsize=34, fontfamily='Futura', fontweight='bold',
                  alpha=0.25, transform=ax_t.transAxes, va='top')

        # Priority label
        ax_t.text(0.07, 0.82, t['priority'], color=t['color'],
                  fontsize=14, fontfamily='Futura', fontweight='bold',
                  transform=ax_t.transAxes, va='top')

        # Channel pills
        for j, (ch, cc, rv) in enumerate(zip(t['channels'], t['ch_cols'], t['roas'])):
            py = 0.61 - j * 0.16
            ax_t.add_patch(FancyBboxPatch((0.05, py), 0.90, 0.12,
                                           boxstyle='round,pad=0.01',
                                           facecolor=cc, alpha=0.20))
            ax_t.add_patch(Rectangle((0.05, py), 0.015, 0.12,
                                      facecolor=cc, alpha=0.8))
            ax_t.text(0.10, py + 0.06, ch, color=OFFWHITE, fontsize=9,
                      fontfamily='Helvetica Neue', va='center',
                      transform=ax_t.transAxes)
            ax_t.text(0.93, py + 0.06, rv, color=cc, fontsize=10,
                      fontfamily='Futura', fontweight='bold',
                      ha='right', va='center', transform=ax_t.transAxes)

        # Action text
        ax_t.text(0.07, 0.35, t['action'], color=MUTED, fontsize=8,
                  fontfamily='Helvetica Neue', transform=ax_t.transAxes,
                  va='top', linespacing=1.5)

        ax_t.set_xlim(0, 1); ax_t.set_ylim(0, 1)

    # ── Next steps panel ──
    ax_ns = fig.add_axes([0.055, 0.095, 0.89, 0.085])
    ax_ns.set_facecolor(CARD2)
    for sp in ax_ns.spines.values(): sp.set_visible(False)
    ax_ns.set_xticks([]); ax_ns.set_yticks([])

    steps = [
        'Clean 42 anomaly records',
        'Audit TikTok creative & targeting',
        'Investigate Jul–Oct 2025 ROAS dip',
        'Build Google Sheets dashboard w/ slicers',
        'Model top-performer ROAS factors (>70×)',
    ]

    ax_ns.text(0.01, 0.65, 'NEXT STEPS:', color=MUTED, fontsize=7,
               fontfamily='Helvetica Neue', fontweight='bold',
               transform=ax_ns.transAxes, va='center')
    for si, step in enumerate(steps):
        sx = 0.10 + si * 0.178
        ax_ns.text(sx, 0.65, f'→  {step}', color=OFFWHITE, fontsize=7,
                   fontfamily='Helvetica Neue', transform=ax_ns.transAxes,
                   va='center')

    ax_ns.set_xlim(0, 1); ax_ns.set_ylim(0, 1)

    # Footer
    hline(fig, 0.055, 0.95, 0.068)
    fig.text(0.06, 0.035, 'windata.id  ·  AdBlitz Agency', fontsize=7.5,
             color=DIM, fontfamily='Helvetica Neue')
    fig.text(0.95, 0.035, '07', fontsize=7.5, color=DIM,
             fontfamily='Helvetica Neue', ha='right')

    pdf.savefig(fig, facecolor=BG, bbox_inches='tight', pad_inches=0)
    plt.close(fig)
    print("Slide 7 done")


# ─── SLIDE 8: CLOSING ────────────────────────────────────────────────────────────

def slide_closing(pdf):
    fig = new_slide()

    ax_g = fig.add_axes([0, 0, 1, 1])
    clear_ax(ax_g)
    for i in np.arange(0, 1.01, 0.04):
        ax_g.axhline(i, color=LINE, lw=0.3, alpha=0.3)
        ax_g.axvline(i, color=LINE, lw=0.3, alpha=0.3)
    ax_g.set_xlim(0, 1); ax_g.set_ylim(0, 1); ax_g.set_zorder(0)

    # Center accent slab
    mid = fig.add_axes([0.25, 0.25, 0.50, 0.50])
    mid.set_facecolor(CARD)
    for sp in mid.spines.values(): sp.set_visible(False)
    mid.set_xticks([]); mid.set_yticks([])

    mid.text(0.5, 0.78, 'ADBLITZ AGENCY', ha='center', color=TEAL,
             fontsize=9, fontfamily='Helvetica Neue', fontweight='bold',
             transform=mid.transAxes)
    mid.text(0.5, 0.58, '11.67×', ha='center', color=WHITE,
             fontsize=52, fontfamily='Futura', fontweight='bold',
             transform=mid.transAxes)
    mid.text(0.5, 0.42, 'Overall ROAS', ha='center', color=MUTED,
             fontsize=11, fontfamily='Helvetica Neue',
             transform=mid.transAxes)

    mid.add_patch(Rectangle((0.15, 0.28), 0.70, 0.002,
                             facecolor=LINE, alpha=0.6))

    mid.text(0.5, 0.18, '"Half the money I spend on advertising is wasted;\nthe trouble is I don\'t know which half."',
             ha='center', color=DIM, fontsize=7.5, fontfamily='Helvetica Neue',
             transform=mid.transAxes, style='italic', linespacing=1.5)

    mid.set_xlim(0, 1); mid.set_ylim(0, 1)

    # Corner accents
    for (x, y, w, h) in [(0,0.94,0.24,0.06), (0.76,0.94,0.24,0.06),
                          (0,0,0.24,0.06),    (0.76,0,0.24,0.06)]:
        corner = fig.add_axes([x, y, w, h])
        corner.set_facecolor(CARD2)
        for sp in corner.spines.values(): sp.set_visible(False)
        corner.set_xticks([]); corner.set_yticks([])

    fig.text(0.5, 0.97, 'windata.id — Data Analytics Training', ha='center',
             color=DIM, fontsize=7.5, fontfamily='Helvetica Neue')
    fig.text(0.5, 0.035, 'Performance Marketing Tracker  ·  DAY 05  ·  Marketing Campaign',
             ha='center', color=DIM, fontsize=7.5, fontfamily='Helvetica Neue')
    fig.text(0.95, 0.035, '08', fontsize=7.5, color=DIM,
             fontfamily='Helvetica Neue', ha='right')

    pdf.savefig(fig, facecolor=BG, bbox_inches='tight', pad_inches=0)
    plt.close(fig)
    print("Slide 8 done")


# ─── RENDER ALL ─────────────────────────────────────────────────────────────────

with PdfPages(OUT) as pdf:
    slide_cover(pdf)
    slide_executive(pdf)
    slide_channel_roas(pdf)
    slide_spend_revenue(pdf)
    slide_monthly(pdf)
    slide_data_quality(pdf)
    slide_recommendations(pdf)
    slide_closing(pdf)

print(f"\nPresentation saved to:\n{OUT}")
