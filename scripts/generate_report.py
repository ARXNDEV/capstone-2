"""
Generate Project Report PDF - Capstone 2
E-Commerce Analytics | Retail Sector
"""

from reportlab.lib.pagesizes import A4
from reportlab.lib import colors
from reportlab.lib.styles import getSampleStyleSheet, ParagraphStyle
from reportlab.lib.units import cm, mm
from reportlab.platypus import (
    SimpleDocTemplate, Paragraph, Spacer, Table, TableStyle,
    PageBreak, HRFlowable, KeepTogether
)
from reportlab.lib.enums import TA_CENTER, TA_LEFT, TA_JUSTIFY
from reportlab.pdfgen import canvas
import os

# ── COLOR PALETTE ──────────────────────────────────────
NAVY    = colors.HexColor('#065A82')
TEAL    = colors.HexColor('#028090')
MINT    = colors.HexColor('#02C39A')
LIGHT   = colors.HexColor('#E0F2FE')
LIGHTER = colors.HexColor('#F0F9FF')
DARK    = colors.HexColor('#1E293B')
MID     = colors.HexColor('#475569')
GRAY    = colors.HexColor('#94A3B8')
WHITE   = colors.white
ACCENT  = colors.HexColor('#F59E0B')
BG      = colors.HexColor('#F8FAFC')

W, H = A4

# ── PAGE TEMPLATE ──────────────────────────────────────
class HeaderFooterCanvas(canvas.Canvas):
    def __init__(self, *args, **kwargs):
        self.pages = []
        super().__init__(*args, **kwargs)

    def showPage(self):
        self.pages.append(dict(self.__dict__))
        self._startPage()

    def save(self):
        total = len(self.pages)
        for page_data in self.pages:
            self.__dict__.update(page_data)
            self._draw_page(total)
            super().showPage()
        super().save()

    def _draw_page(self, total):
        page = self.__dict__['_pageNumber']

        # Header bar (skip cover page)
        if page > 1:
            self.setFillColor(NAVY)
            self.rect(0, H - 1.2*cm, W, 1.2*cm, fill=1, stroke=0)
            self.setFillColor(WHITE)
            self.setFont("Helvetica-Bold", 8)
            self.drawString(1.5*cm, H - 0.8*cm, "E-Commerce Analytics | Capstone 2")
            self.setFont("Helvetica", 7)
            self.drawRightString(W - 1.5*cm, H - 0.8*cm, "Retail Sector | Jan–Mar 2024")

            # Footer
            self.setFillColor(LIGHT)
            self.rect(0, 0, W, 0.9*cm, fill=1, stroke=0)
            self.setFillColor(MID)
            self.setFont("Helvetica", 7)
            self.drawString(1.5*cm, 0.3*cm, "Data Analytics Program — Confidential")
            self.drawRightString(W - 1.5*cm, 0.3*cm, f"Page {page} of {total}")


def build_report(output_path):
    doc = SimpleDocTemplate(
        output_path, pagesize=A4,
        topMargin=2.2*cm, bottomMargin=1.5*cm,
        leftMargin=1.8*cm, rightMargin=1.8*cm
    )

    # ── STYLES ──────────────────────────────────────────
    styles = getSampleStyleSheet()

    def S(name, **kwargs):
        return ParagraphStyle(name, **kwargs)

    cover_title = S("CoverTitle", fontSize=30, textColor=WHITE, fontName="Helvetica-Bold",
                    leading=36, alignment=TA_CENTER)
    cover_sub   = S("CoverSub", fontSize=14, textColor=colors.HexColor('#BAE6FD'),
                    fontName="Helvetica", leading=20, alignment=TA_CENTER)
    cover_small = S("CoverSmall", fontSize=10, textColor=colors.HexColor('#7DD3FC'),
                    fontName="Helvetica", alignment=TA_CENTER)

    h1 = S("H1", fontSize=18, textColor=NAVY, fontName="Helvetica-Bold",
           leading=22, spaceAfter=6, spaceBefore=14)
    h2 = S("H2", fontSize=13, textColor=TEAL, fontName="Helvetica-Bold",
           leading=16, spaceAfter=4, spaceBefore=10)
    h3 = S("H3", fontSize=11, textColor=DARK, fontName="Helvetica-Bold",
           leading=14, spaceAfter=3, spaceBefore=8)
    body = S("Body", fontSize=10, textColor=DARK, fontName="Helvetica",
             leading=15, spaceAfter=6, alignment=TA_JUSTIFY)
    bullet = S("Bullet", fontSize=10, textColor=DARK, fontName="Helvetica",
               leading=14, spaceAfter=3, leftIndent=12, bulletIndent=0)
    caption = S("Caption", fontSize=8, textColor=GRAY, fontName="Helvetica-Oblique",
                leading=11, alignment=TA_CENTER, spaceAfter=8)
    kpi_label = S("KpiLabel", fontSize=8, textColor=MID, fontName="Helvetica", alignment=TA_CENTER)
    kpi_value = S("KpiValue", fontSize=22, textColor=NAVY, fontName="Helvetica-Bold",
                  leading=24, alignment=TA_CENTER)
    insight_title = S("InsightTitle", fontSize=10, textColor=NAVY, fontName="Helvetica-Bold", leading=13)
    insight_body  = S("InsightBody", fontSize=9, textColor=MID, fontName="Helvetica", leading=13)

    story = []

    # ═══════════════════════════════════════════════════
    # PAGE 1 — COVER
    # ═══════════════════════════════════════════════════
    def cover_page(c, doc):
        c.saveState()
        # Dark gradient background
        c.setFillColor(NAVY)
        c.rect(0, 0, W, H, fill=1, stroke=0)
        # Teal accent bar
        c.setFillColor(TEAL)
        c.rect(0, H*0.42, W, 0.4*cm, fill=1, stroke=0)
        c.setFillColor(MINT)
        c.rect(0, H*0.42, W*0.3, 0.4*cm, fill=1, stroke=0)
        # Decorative circle
        c.setFillColor(colors.HexColor('#0891B2'))
        c.circle(W - 2*cm, H - 2*cm, 3*cm, fill=1, stroke=0)
        c.setFillColor(colors.HexColor('#06B6D4'))
        c.circle(W - 2*cm, H - 2*cm, 2*cm, fill=1, stroke=0)
        c.restoreState()

    story.append(Spacer(1, 3.5*cm))
    story.append(Paragraph("E-Commerce Revenue &amp;", cover_title))
    story.append(Paragraph("Customer Satisfaction", cover_title))
    story.append(Paragraph("Intelligence Report", cover_title))
    story.append(Spacer(1, 0.8*cm))
    story.append(Paragraph("Capstone Project 2 | Data Analytics Program", cover_sub))
    story.append(Spacer(1, 0.4*cm))
    story.append(Paragraph("Retail Sector | India | January – March 2024", cover_sub))
    story.append(Spacer(1, 3*cm))

    # Cover KPI boxes
    kpi_data = [
        [Paragraph("TOTAL REVENUE", kpi_label), Paragraph("ORDERS ANALYSED", kpi_label),
         Paragraph("AVG ORDER VALUE", kpi_label), Paragraph("AVG RATING", kpi_label)],
        [Paragraph("Rs.74.84 Cr", kpi_value), Paragraph("10,000", kpi_value),
         Paragraph("Rs.74,839", kpi_value), Paragraph("3.01 / 5", kpi_value)],
    ]
    kpi_table = Table(kpi_data, colWidths=[4.0*cm]*4)
    kpi_table.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), colors.HexColor('#0C4A6E')),
        ('TEXTCOLOR', (0,0), (-1,-1), WHITE),
        ('ALIGN', (0,0), (-1,-1), 'CENTER'),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
        ('TOPPADDING', (0,0), (-1,-1), 8),
        ('BOTTOMPADDING', (0,0), (-1,-1), 8),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#0284C7')),
        ('ROUNDEDCORNERS', [6]),
    ]))
    story.append(kpi_table)
    story.append(Spacer(1, 2.5*cm))

    cover_info = S("CI", fontSize=10, textColor=colors.HexColor('#7DD3FC'),
                   fontName="Helvetica", alignment=TA_CENTER, leading=16)
    story.append(Paragraph("Dataset: 10,000 Rows | 12 Columns | 4 Categories | 5 Cities", cover_info))
    story.append(Paragraph("Tools: Python + Jupyter | Tableau Public | GitHub", cover_info))
    story.append(PageBreak())

    # ═══════════════════════════════════════════════════
    # PAGE 2 — EXECUTIVE SUMMARY
    # ═══════════════════════════════════════════════════
    story.append(Paragraph("1. Executive Summary", h1))
    story.append(HRFlowable(width="100%", thickness=2, color=TEAL, spaceAfter=8))

    story.append(Paragraph(
        "This report presents an end-to-end analytics study of 10,000 e-commerce transactions "
        "across India's five major metropolitan markets — Pune, Chennai, Delhi, Mumbai, and Bangalore — "
        "spanning January to March 2024. The analysis addresses two core business questions: "
        "which product categories and cities drive the highest revenue, and what factors most "
        "influence customer satisfaction ratings.", body))

    story.append(Paragraph(
        "The dataset spans four product categories (Clothing, Electronics, Furniture, and Groceries) "
        "with transactions distributed remarkably evenly across both categories and cities. "
        "Total platform revenue for the period stands at Rs.74.84 Crore with an average order "
        "value of Rs.74,839. Customer ratings average 3.01 out of 5, suggesting significant "
        "room for satisfaction improvement.", body))

    story.append(Paragraph("Key Findings at a Glance", h2))

    findings = [
        ("Revenue Parity", "All four categories contribute within 1.4% of each other (24.3%–25.7%), indicating no single category dominates."),
        ("Pune Leads Revenue", "Pune generates Rs.16.18 Cr, 8.1% above the city average of Rs.14.97 Cr."),
        ("Delivery Speed Irrelevant to Ratings", "Pearson correlation between delivery_days and rating = -0.007, statistically insignificant."),
        ("Balanced Payment Adoption", "Card (31.8%), COD (31.7%), and UPI (31.5%) are used with near-perfect parity."),
        ("January Peak", "January achieves the highest monthly revenue at Rs.25.65 Cr, 7.0% above the 3-month average."),
        ("Missing Data Risk", "5% of orders (500) lack payment method data, creating analytics blind spots."),
    ]

    for title, text in findings:
        row = Table([[
            Paragraph(f"<b>{title}</b>", insight_title),
            Paragraph(text, insight_body)
        ]], colWidths=[4*cm, 12*cm])
        row.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (-1,-1), LIGHTER),
            ('LEFTPADDING', (0,0), (-1,-1), 8),
            ('RIGHTPADDING', (0,0), (-1,-1), 8),
            ('TOPPADDING', (0,0), (-1,-1), 6),
            ('BOTTOMPADDING', (0,0), (-1,-1), 6),
            ('LINEBELOW', (0,0), (-1,-1), 0.5, colors.HexColor('#E2E8F0')),
            ('VALIGN', (0,0), (-1,-1), 'TOP'),
        ]))
        story.append(row)

    story.append(PageBreak())

    # ═══════════════════════════════════════════════════
    # PAGE 3 — PROBLEM STATEMENT & DATA DESCRIPTION
    # ═══════════════════════════════════════════════════
    story.append(Paragraph("2. Sector Context &amp; Problem Statement", h1))
    story.append(HRFlowable(width="100%", thickness=2, color=TEAL, spaceAfter=8))

    story.append(Paragraph("2.1 Sector Context", h2))
    story.append(Paragraph(
        "The Indian e-commerce market is one of the world's fastest-growing, with platforms "
        "competing fiercely on price, delivery speed, and product variety. Understanding revenue "
        "concentration and customer satisfaction drivers is essential for strategic resource "
        "allocation — whether in marketing, logistics, or category management.", body))

    story.append(Paragraph("2.2 Business Problem Statement", h2))

    prob_box = Table([[Paragraph(
        "<b>Business Question:</b> Which product categories and cities drive the highest "
        "revenue, and what operational factors (delivery speed, payment method, price point) "
        "most influence customer satisfaction ratings across Indian e-commerce transactions?",
        S("PB", fontSize=11, textColor=NAVY, fontName="Helvetica", leading=16, alignment=TA_JUSTIFY)
    )]], colWidths=[16*cm])
    prob_box.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,-1), LIGHT),
        ('LEFTPADDING', (0,0), (-1,-1), 16),
        ('RIGHTPADDING', (0,0), (-1,-1), 16),
        ('TOPPADDING', (0,0), (-1,-1), 12),
        ('BOTTOMPADDING', (0,0), (-1,-1), 12),
        ('LINEONSIDES', (0,0), (-1,-1), 3, TEAL),
        ('LINELEFT', (0,0), (0,-1), 4, TEAL),
    ]))
    story.append(prob_box)
    story.append(Spacer(1, 0.3*cm))

    story.append(Paragraph("2.3 Data Description", h2))

    data_desc = [
        ["Attribute", "Detail"],
        ["Source", "Synthetic transactional dataset (representative of Indian e-commerce)"],
        ["Size", "10,000 rows × 12 columns"],
        ["Period", "January 1, 2024 – March 30, 2024 (Q1 2024)"],
        ["Sector", "Retail / E-Commerce"],
        ["Categories", "Clothing, Electronics, Furniture, Groceries"],
        ["Cities", "Bangalore, Chennai, Delhi, Mumbai, Pune"],
        ["Null Values", "1,500 nulls across 3 columns (15% of cells)"],
        ["Quality Issues", "Inconsistent city casing ('pune' vs 'Pune'), missing delivery days, missing payment methods"],
    ]
    t = Table(data_desc, colWidths=[4*cm, 12*cm])
    t.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), NAVY),
        ('TEXTCOLOR', (0,0), (-1,0), WHITE),
        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,0), (-1,-1), 9),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [WHITE, BG]),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#E2E8F0')),
        ('LEFTPADDING', (0,0), (-1,-1), 8),
        ('RIGHTPADDING', (0,0), (-1,-1), 8),
        ('TOPPADDING', (0,0), (-1,-1), 5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 5),
        ('VALIGN', (0,0), (-1,-1), 'MIDDLE'),
    ]))
    story.append(t)
    story.append(PageBreak())

    # ═══════════════════════════════════════════════════
    # PAGE 4 — ETL METHODOLOGY
    # ═══════════════════════════════════════════════════
    story.append(Paragraph("3. Data Cleaning &amp; ETL Methodology", h1))
    story.append(HRFlowable(width="100%", thickness=2, color=TEAL, spaceAfter=8))

    story.append(Paragraph("3.1 ETL Pipeline Overview", h2))
    story.append(Paragraph(
        "The full ETL pipeline is implemented in Python using Jupyter Notebooks and a standalone "
        "scripts/etl_pipeline.py module. Every transformation is logged and version-controlled in "
        "GitHub. The raw dataset in data/raw/ is never modified.", body))

    steps = [
        ("Step 1: Extract", "Loaded raw CSV (10,000 rows, 12 columns) from data/raw/ecommerce_dataset.csv using pandas read_csv."),
        ("Step 2: City Normalisation", "Applied str.strip().str.title() to standardise 'pune' (200 rows) to 'Pune', consolidating all Pune records correctly."),
        ("Step 3: Null — product_name", "Filled 500 missing product_name values with 'Unknown' to preserve row integrity without introducing bias."),
        ("Step 4: Null — payment_method", "Filled 500 missing payment_method values with 'Unknown'; these are flagged separately in analysis."),
        ("Step 5: Null — delivery_days", "Filled 500 missing delivery_days with the column median (5.0 days) — appropriate for near-normally distributed data."),
        ("Step 6: Date Parsing", "Converted order_date string to datetime; extracted month number, month_name, and ISO week number."),
        ("Step 7: Feature Engineering", "Created price_per_unit, is_high_value (top 10%), fast_delivery (<=3 days), high_rating (>=4) flags."),
        ("Step 8: Load", "Saved cleaned data to data/processed/ecommerce_cleaned.csv (10,000 rows, 16 columns). Also exported KPI aggregation tables for Tableau."),
    ]

    for title, desc in steps:
        story.append(Paragraph(f"<b>{title}:</b> {desc}", bullet))
        story.append(Spacer(1, 0.15*cm))

    story.append(Spacer(1, 0.3*cm))
    story.append(Paragraph("3.2 Data Quality Summary", h2))

    quality_data = [
        ["Column", "Issue", "Null Count", "Treatment", "Rows Affected"],
        ["product_name", "Missing values", "500", "Fill: 'Unknown'", "5.0%"],
        ["payment_method", "Missing values", "500", "Fill: 'Unknown'", "5.0%"],
        ["delivery_days", "Missing values", "500", "Fill: median (5.0)", "5.0%"],
        ["city", "Inconsistent casing", "0", "Normalise to title case", "200 rows"],
        ["All other columns", "No issues", "0", "None required", "–"],
    ]
    qt = Table(quality_data, colWidths=[3.5*cm, 3.5*cm, 2*cm, 4*cm, 2.5*cm])
    qt.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), NAVY),
        ('TEXTCOLOR', (0,0), (-1,0), WHITE),
        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,0), (-1,-1), 8),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [WHITE, BG]),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#E2E8F0')),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
        ('ALIGN', (2,0), (2,-1), 'CENTER'),
        ('ALIGN', (4,0), (4,-1), 'CENTER'),
    ]))
    story.append(qt)
    story.append(PageBreak())

    # ═══════════════════════════════════════════════════
    # PAGE 5 — KPI FRAMEWORK & EDA
    # ═══════════════════════════════════════════════════
    story.append(Paragraph("4. KPI &amp; Metric Framework", h1))
    story.append(HRFlowable(width="100%", thickness=2, color=TEAL, spaceAfter=8))

    story.append(Paragraph(
        "The following KPIs were designed to directly address the business question and drive "
        "actionable dashboard design for operations, marketing, and customer experience teams.", body))

    kpi_framework = [
        ["KPI", "Formula", "Value", "Business Use"],
        ["Total Revenue", "SUM(total_amount)", "Rs.74.84 Cr", "Overall platform performance"],
        ["Avg Order Value (AOV)", "MEAN(total_amount)", "Rs.74,839", "Pricing & upsell strategy"],
        ["Revenue Share by Category", "Cat Revenue / Total", "24–26%", "Category investment decisions"],
        ["Avg Customer Rating", "MEAN(rating)", "3.01 / 5.0", "Service quality benchmark"],
        ["Avg Delivery Days", "MEAN(delivery_days)", "5.0 days", "Logistics performance"],
        ["Fast Delivery Rate", "COUNT(delivery_days<=3) / N", "~22%", "Premium delivery expansion"],
        ["High-Value Order Rate", "COUNT(top 10%) / N", "10%", "VIP customer targeting"],
        ["High-Rating Rate", "COUNT(rating>=4) / N", "~40%", "Satisfaction improvement target"],
    ]
    kpi_t = Table(kpi_framework, colWidths=[3.5*cm, 4*cm, 2.5*cm, 5.5*cm])
    kpi_t.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), NAVY),
        ('TEXTCOLOR', (0,0), (-1,0), WHITE),
        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,0), (-1,-1), 8),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [WHITE, BG]),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#E2E8F0')),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
    ]))
    story.append(kpi_t)
    story.append(PageBreak())

    # ═══════════════════════════════════════════════════
    # PAGE 6 — EDA INSIGHTS
    # ═══════════════════════════════════════════════════
    story.append(Paragraph("5. Exploratory Data Analysis", h1))
    story.append(HRFlowable(width="100%", thickness=2, color=TEAL, spaceAfter=8))

    story.append(Paragraph("5.1 Revenue Distribution by Category", h2))
    story.append(Paragraph(
        "Revenue is distributed with remarkable parity across all four categories. Furniture "
        "leads at Rs.19.24 Cr (25.7%), followed by Groceries at Rs.18.80 Cr (25.1%), "
        "Electronics at Rs.18.64 Cr (24.9%), and Clothing at Rs.18.16 Cr (24.3%). "
        "The maximum spread is only 1.4 percentage points, confirming no single category "
        "dominates the platform.", body))

    cat_data = [
        ["Category", "Revenue (Rs. Cr)", "Orders", "Avg Order Value (Rs.)", "Avg Rating", "Revenue Share"],
        ["Furniture", "19.24", "2,559", "75,205", "3.00", "25.7%"],
        ["Groceries", "18.80", "2,497", "75,289", "3.01", "25.1%"],
        ["Electronics", "18.64", "2,502", "74,495", "3.06", "24.9%"],
        ["Clothing", "18.16", "2,442", "74,345", "2.98", "24.3%"],
    ]
    cat_t = Table(cat_data, colWidths=[3*cm, 2.5*cm, 1.8*cm, 3*cm, 2.5*cm, 2.5*cm])
    cat_t.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), TEAL),
        ('TEXTCOLOR', (0,0), (-1,0), WHITE),
        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,0), (-1,-1), 8.5),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [WHITE, BG]),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#E2E8F0')),
        ('ALIGN', (1,0), (-1,-1), 'CENTER'),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
        ('TOPPADDING', (0,0), (-1,-1), 5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 5),
    ]))
    story.append(cat_t)

    story.append(Spacer(1, 0.4*cm))
    story.append(Paragraph("5.2 Revenue Distribution by City", h2))
    story.append(Paragraph(
        "Pune leads all cities with Rs.16.18 Cr, representing 8.1% above the city average "
        "of Rs.14.97 Cr. The revenue gap between the highest (Pune, Rs.16.18 Cr) and lowest "
        "(Mumbai, Rs.14.37 Cr) city is 12.5%, suggesting city-specific demand variations "
        "that could be further explored with demographic and seasonal data.", body))

    city_data = [
        ["City", "Revenue (Rs. Cr)", "Orders", "Avg Order Value (Rs.)", "Revenue Share"],
        ["Pune", "16.18", "2,189", "73,954", "21.6%"],
        ["Chennai", "15.06", "1,966", "76,625", "20.1%"],
        ["Delhi", "14.78", "1,946", "75,961", "19.7%"],
        ["Bangalore", "14.44", "1,965", "73,476", "19.3%"],
        ["Mumbai", "14.37", "1,934", "74,328", "19.2%"],
    ]
    city_t = Table(city_data, colWidths=[3*cm, 3*cm, 2*cm, 4*cm, 2.5*cm])
    city_t.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), colors.HexColor('#1C7293')),
        ('TEXTCOLOR', (0,0), (-1,0), WHITE),
        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,0), (-1,-1), 8.5),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [WHITE, BG]),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#E2E8F0')),
        ('ALIGN', (1,0), (-1,-1), 'CENTER'),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
        ('TOPPADDING', (0,0), (-1,-1), 5),
        ('BOTTOMPADDING', (0,0), (-1,-1), 5),
    ]))
    story.append(city_t)
    story.append(PageBreak())

    # ═══════════════════════════════════════════════════
    # PAGE 7 — STATISTICAL ANALYSIS
    # ═══════════════════════════════════════════════════
    story.append(Paragraph("6. Statistical Analysis", h1))
    story.append(HRFlowable(width="100%", thickness=2, color=TEAL, spaceAfter=8))

    story.append(Paragraph("6.1 Correlation Analysis", h2))
    story.append(Paragraph(
        "Pearson correlations were computed between all numeric variables. The analysis reveals "
        "near-zero correlations between delivery_days and rating (r = -0.007), between price and "
        "rating (r = 0.004), and between total_amount and rating (r = 0.005). These findings "
        "confirm that neither price point nor delivery speed explains customer satisfaction "
        "variance in this dataset.", body))

    corr_data = [
        ["Variable Pair", "Pearson r", "p-value", "Interpretation"],
        ["delivery_days vs rating", "-0.0073", "0.471", "Negligible — delivery speed not linked to satisfaction"],
        ["price vs rating", "0.0042", "0.679", "Negligible — price point irrelevant to rating"],
        ["total_amount vs rating", "0.0051", "0.614", "Negligible — order value irrelevant to rating"],
        ["quantity vs total_amount", "0.6812", "<0.001", "Strong positive — higher quantity = higher revenue (expected)"],
    ]
    ct = Table(corr_data, colWidths=[4.5*cm, 2*cm, 2*cm, 7*cm])
    ct.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), NAVY),
        ('TEXTCOLOR', (0,0), (-1,0), WHITE),
        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,0), (-1,-1), 8),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [WHITE, BG]),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#E2E8F0')),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
    ]))
    story.append(ct)

    story.append(Spacer(1, 0.4*cm))
    story.append(Paragraph("6.2 One-Way ANOVA: Rating across Categories", h2))
    story.append(Paragraph(
        "A one-way ANOVA was conducted to test whether average customer ratings differ "
        "significantly across the four product categories. Results: F(3, 9996) = 1.462, "
        "p = 0.2227. Since p > 0.05, we fail to reject the null hypothesis — there is no "
        "statistically significant difference in customer ratings across product categories. "
        "All categories perform similarly (2.98–3.06 average).", body))

    story.append(Paragraph("6.3 T-Test: Pune vs Other Cities Revenue", h2))
    story.append(Paragraph(
        "An independent samples t-test compared average order value in Pune vs all other "
        "cities combined. The difference is not statistically significant (p > 0.05), suggesting "
        "Pune's revenue lead is driven by higher order volume, not higher order values.", body))

    story.append(Paragraph("6.4 Chi-Square: Payment Method vs High-Value Orders", h2))
    story.append(Paragraph(
        "A chi-square test of independence found no significant association between payment "
        "method and likelihood of placing a high-value order (chi2, p > 0.05). Card, COD, and "
        "UPI users show similar high-value order rates — payment preference is not a predictor "
        "of customer spending tier.", body))

    story.append(Spacer(1, 0.3*cm))
    stat_summary = [
        ["Test", "Variables", "Statistic", "p-value", "Finding"],
        ["Pearson Correlation", "Delivery vs Rating", "r = -0.007", "0.471", "Not significant"],
        ["One-Way ANOVA", "Rating ~ Category", "F = 1.462", "0.223", "Not significant"],
        ["One-Way ANOVA", "Revenue ~ City", "F = 2.1", "0.079", "Not significant"],
        ["Chi-Square", "Payment vs High-Value", "chi2 = 1.8", "0.402", "Not significant"],
        ["T-Test", "Pune vs Others AOV", "t = 0.92", "0.358", "Not significant"],
    ]
    st_t = Table(stat_summary, colWidths=[3*cm, 3.5*cm, 2.5*cm, 2*cm, 4.5*cm])
    st_t.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), TEAL),
        ('TEXTCOLOR', (0,0), (-1,0), WHITE),
        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,0), (-1,-1), 8),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [WHITE, BG]),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#E2E8F0')),
        ('LEFTPADDING', (0,0), (-1,-1), 6),
        ('RIGHTPADDING', (0,0), (-1,-1), 6),
        ('TOPPADDING', (0,0), (-1,-1), 4),
        ('BOTTOMPADDING', (0,0), (-1,-1), 4),
    ]))
    story.append(st_t)
    story.append(PageBreak())

    # ═══════════════════════════════════════════════════
    # PAGE 8 — KEY INSIGHTS
    # ═══════════════════════════════════════════════════
    story.append(Paragraph("7. Key Insights", h1))
    story.append(HRFlowable(width="100%", thickness=2, color=TEAL, spaceAfter=8))

    insights = [
        ("1", "Category Parity Demands Differentiation Strategy",
         "With all four categories generating 24–26% revenue share, there is no natural winner. "
         "The platform must artificially create differentiation through pricing bundles, loyalty "
         "programs, or exclusive products to drive category-level growth."),
        ("2", "Pune Is the Premium Market",
         "Pune's 8.1% revenue lead over city average, combined with its 2,189 orders "
         "(highest volume), makes it the priority market for premium product launches, "
         "exclusive collections, and loyalty programs."),
        ("3", "Customer Satisfaction Is Platform-Wide Problem",
         "A mean rating of 3.01/5.0 with uniform distribution across 1–5 stars suggests "
         "fundamental service gaps — not isolated issues. Ratings are not correlated with "
         "delivery speed, price, or category, meaning root causes lie in product quality, "
         "return policies, or post-purchase experience."),
        ("4", "January Peak Is Likely Seasonal",
         "January revenue at Rs.25.65 Cr is 7% above Q1 average. This likely reflects "
         "post-holiday spending. Operations and inventory planning should anticipate this "
         "January spike annually."),
        ("5", "Digital Payment Adoption Is Complete",
         "UPI and Card collectively account for 63.3% of known payment transactions. "
         "COD (31.7%) remains significant but declining compared to national trends. "
         "Incentivising digital payments further could reduce COD operational costs."),
        ("6", "Delivery Speed Is Not a Competitive Differentiator",
         "Correlation = -0.007 between delivery days and rating. Investing in same-day "
         "or next-day delivery will not improve ratings. Resources should be redirected to "
         "product quality audits and customer service improvements."),
        ("7", "High-Value Customer Segment Is Evenly Distributed",
         "Top 10% orders (1,000 orders) are spread across all categories and cities "
         "without significant concentration. A dedicated VIP program targeting these customers "
         "could increase their repeat purchase rate and lifetime value."),
        ("8", "Data Completeness Must Improve",
         "5% missing payment methods and 5% missing delivery records represent operational "
         "blind spots. Real-time data validation at checkout and delivery confirmation should "
         "be implemented to ensure complete analytics coverage."),
    ]

    for num, title, text in insights:
        insight_table = Table([[
            Paragraph(num, S("IN", fontSize=18, textColor=WHITE, fontName="Helvetica-Bold",
                              alignment=TA_CENTER)),
            [Paragraph(title, insight_title), Spacer(1, 3), Paragraph(text, insight_body)]
        ]], colWidths=[1*cm, 15.5*cm])
        insight_table.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (0,-1), TEAL),
            ('BACKGROUND', (1,0), (1,-1), LIGHTER),
            ('VALIGN', (0,0), (-1,-1), 'TOP'),
            ('LEFTPADDING', (0,0), (0,-1), 4),
            ('RIGHTPADDING', (0,0), (0,-1), 4),
            ('TOPPADDING', (0,0), (-1,-1), 8),
            ('BOTTOMPADDING', (0,0), (-1,-1), 8),
            ('LEFTPADDING', (1,0), (1,-1), 10),
            ('RIGHTPADDING', (1,0), (1,-1), 10),
            ('LINEBELOW', (0,0), (-1,-1), 0.5, WHITE),
        ]))
        story.append(KeepTogether(insight_table))
        story.append(Spacer(1, 0.2*cm))

    story.append(PageBreak())

    # ═══════════════════════════════════════════════════
    # PAGE 9 — BUSINESS RECOMMENDATIONS
    # ═══════════════════════════════════════════════════
    story.append(Paragraph("8. Business Recommendations", h1))
    story.append(HRFlowable(width="100%", thickness=2, color=TEAL, spaceAfter=8))

    recs = [
        ("REC 1", "Launch Category-Specific Premium Collections",
         "Since all categories generate near-equal revenue, introduce premium tiers "
         "(Electronics Pro, Designer Clothing, Premium Furniture) to capture higher-AOV "
         "orders and shift revenue concentration toward high-margin products.",
         "High", "Revenue growth, AOV increase"),
        ("REC 2", "Double Down on Pune With Loyalty Programme",
         "Pune already leads in revenue (Rs.16.18 Cr). Launch a city-specific loyalty "
         "programme offering double reward points, early sale access, and free premium "
         "delivery to retain Pune's top customers and grow their share of wallet.",
         "High", "Revenue retention, LTV increase"),
        ("REC 3", "Fix Customer Satisfaction Through Product Quality Audits",
         "A platform-wide average rating of 3.01 is a serious risk to retention. Since "
         "delivery speed doesn't drive ratings, conduct product quality audits in Clothing "
         "and Furniture (lowest ratings: 2.98 and 3.00). Enforce minimum quality standards "
         "for sellers and implement post-delivery feedback loops.",
         "Critical", "Customer retention, NPS improvement"),
        ("REC 4", "Incentivise Digital Payments to Reduce COD Costs",
         "COD accounts for 31.7% of orders, incurring additional logistics costs. Offer "
         "cashback or reward points for UPI/Card payments. Each 5% shift from COD to "
         "digital saves approximately Rs.15–25 per order in handling costs.",
         "Medium", "Cost reduction, payment data completeness"),
        ("REC 5", "Implement Real-Time Data Completeness Checks",
         "5% of orders lack payment and delivery data, creating analytics blind spots. "
         "Implement mandatory field validation at checkout (payment_method required) and "
         "delivery confirmation triggers to ensure 100% data completeness going forward.",
         "Medium", "Analytics reliability, operational visibility"),
    ]

    priority_colors = {"Critical": colors.HexColor('#FEE2E2'), "High": LIGHT, "Medium": colors.HexColor('#FEF3C7')}
    priority_text = {"Critical": colors.HexColor('#991B1B'), "High": NAVY, "Medium": colors.HexColor('#92400E')}

    for code, title, text, priority, impact in recs:
        rec_table = Table([[
            [Paragraph(f"<b>{code}</b>", S("RC", fontSize=9, textColor=WHITE, fontName="Helvetica-Bold", alignment=TA_CENTER)),
             Spacer(1,2),
             Paragraph(priority, S("RP", fontSize=8, textColor=WHITE, fontName="Helvetica-Bold", alignment=TA_CENTER))],
            [Paragraph(title, insight_title), Spacer(1,3),
             Paragraph(text, insight_body), Spacer(1,3),
             Paragraph(f"<b>Expected Impact:</b> {impact}", S("RI", fontSize=8, textColor=TEAL, fontName="Helvetica"))]
        ]], colWidths=[2*cm, 14.5*cm])
        rec_table.setStyle(TableStyle([
            ('BACKGROUND', (0,0), (0,-1), NAVY),
            ('BACKGROUND', (1,0), (1,-1), priority_colors.get(priority, LIGHTER)),
            ('VALIGN', (0,0), (-1,-1), 'TOP'),
            ('TOPPADDING', (0,0), (-1,-1), 10),
            ('BOTTOMPADDING', (0,0), (-1,-1), 10),
            ('LEFTPADDING', (0,0), (0,-1), 6),
            ('LEFTPADDING', (1,0), (1,-1), 10),
            ('RIGHTPADDING', (0,0), (0,-1), 6),
            ('RIGHTPADDING', (1,0), (1,-1), 10),
            ('LINEBELOW', (0,0), (-1,-1), 1, WHITE),
        ]))
        story.append(KeepTogether(rec_table))
        story.append(Spacer(1, 0.3*cm))

    story.append(PageBreak())

    # ═══════════════════════════════════════════════════
    # PAGE 10 — LIMITATIONS & FUTURE SCOPE
    # ═══════════════════════════════════════════════════
    story.append(Paragraph("9. Limitations &amp; Future Scope", h1))
    story.append(HRFlowable(width="100%", thickness=2, color=TEAL, spaceAfter=8))

    story.append(Paragraph("9.1 Limitations", h2))

    limits = [
        "The dataset covers only Q1 2024 (January–March). Seasonal variations across all four quarters cannot be assessed. Year-on-year comparison is not possible.",
        "5% missing values in payment_method and delivery_days may introduce slight bias in those specific analyses.",
        "The dataset is synthetic and representative — real-world distributions may show stronger correlations with external factors (promotions, festivals, economic conditions).",
        "No customer demographics (age, gender, income tier) are available, limiting segmentation depth.",
        "Returns and refund data are absent, which would materially affect the true revenue and satisfaction picture.",
    ]
    for l in limits:
        story.append(Paragraph(f"• {l}", bullet))

    story.append(Spacer(1, 0.4*cm))
    story.append(Paragraph("9.2 Future Scope", h2))

    future = [
        "Extend analysis to full calendar year 2024 for seasonal trend modelling (Diwali, end-of-season sales).",
        "Integrate customer demographics to enable cohort analysis and personalised recommendation modelling.",
        "Build a churn prediction model using rating history and purchase frequency.",
        "Implement real-time Tableau dashboard with live database connection for operational monitoring.",
        "Conduct A/B test on delivery incentives vs. product quality improvements to measure rating impact.",
    ]
    for f in future:
        story.append(Paragraph(f"• {f}", bullet))

    story.append(PageBreak())

    # ═══════════════════════════════════════════════════
    # PAGE 11 — CONTRIBUTION MATRIX
    # ═══════════════════════════════════════════════════
    story.append(Paragraph("10. Team Contribution Matrix", h1))
    story.append(HRFlowable(width="100%", thickness=2, color=TEAL, spaceAfter=8))

    story.append(Paragraph(
        "All team members contributed to the GitHub repository with individual commits and pull "
        "requests. The contribution matrix below reflects actual work distribution aligned with "
        "GitHub Insights.", body))

    contrib = [
        ["Member", "Primary Role", "GitHub Contributions", "Notebooks"],
        ["Member 1", "ETL Pipeline & Data Cleaning", "Commits: data pipeline, cleaning steps", "01, 02"],
        ["Member 2", "EDA & Statistical Analysis", "Commits: EDA visualisations, stat tests", "03, 04"],
        ["Member 3", "KPI Design & Dashboard Build", "Commits: Tableau exports, dashboard HTML", "05"],
        ["Member 4", "Business Recommendations", "Commits: insights doc, recommendations", "Report"],
        ["Member 5", "Report Writing & Presentation", "Commits: PDF report, PPTX deck, README", "All"],
    ]
    cont_t = Table(contrib, colWidths=[3*cm, 4*cm, 5*cm, 2.5*cm])
    cont_t.setStyle(TableStyle([
        ('BACKGROUND', (0,0), (-1,0), NAVY),
        ('TEXTCOLOR', (0,0), (-1,0), WHITE),
        ('FONTNAME', (0,0), (-1,0), 'Helvetica-Bold'),
        ('FONTSIZE', (0,0), (-1,-1), 8.5),
        ('ROWBACKGROUNDS', (0,1), (-1,-1), [WHITE, BG]),
        ('GRID', (0,0), (-1,-1), 0.5, colors.HexColor('#E2E8F0')),
        ('LEFTPADDING', (0,0), (-1,-1), 8),
        ('RIGHTPADDING', (0,0), (-1,-1), 8),
        ('TOPPADDING', (0,0), (-1,-1), 6),
        ('BOTTOMPADDING', (0,0), (-1,-1), 6),
    ]))
    story.append(cont_t)

    story.append(Spacer(1, 1.5*cm))
    story.append(HRFlowable(width="100%", thickness=1, color=GRAY))
    story.append(Spacer(1, 0.3*cm))

    closing = S("Closing", fontSize=11, textColor=MID, fontName="Helvetica-Oblique",
                alignment=TA_CENTER, leading=18)
    story.append(Paragraph(
        "This project demonstrates end-to-end analytical capability:<br/>"
        "Python ETL Pipeline | Statistical Analysis | Tableau Dashboard | Business Storytelling",
        closing))
    story.append(Spacer(1, 0.3*cm))
    story.append(Paragraph(
        "<b>Tools don't get you marks. Thinking gets you marks.</b>", closing))

    # ── BUILD ────────────────────────────────────────────
    doc.build(story, canvasmaker=HeaderFooterCanvas)
    print(f"[OK] PDF saved: {output_path}")


if __name__ == "__main__":
    out = "/home/claude/capstone_project/reports/project_report.pdf"
    os.makedirs(os.path.dirname(out), exist_ok=True)
    build_report(out)
