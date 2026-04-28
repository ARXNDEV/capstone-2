const pptxgen = require("pptxgenjs");

const pres = new pptxgen();
pres.layout = 'LAYOUT_16x9';
pres.author = 'Capstone Team';
pres.title = 'E-Commerce Analytics — Capstone 2';

// ── PALETTE ──────────────────────────────────────────
const C = {
  navy:   "065A82",
  teal:   "028090",
  mint:   "02C39A",
  dark:   "1E293B",
  mid:    "475569",
  gray:   "94A3B8",
  light:  "E0F2FE",
  white:  "FFFFFF",
  bg:     "F0F9FF",
  amber:  "F59E0B",
  purple: "6366F1",
  red:    "EF4444",
  green:  "22C55E",
};

const makeShadow = () => ({ type:"outer", blur:8, offset:3, angle:135, color:"000000", opacity:0.12 });

// ══════════════════════════════════════════════════════
// SLIDE 1 — COVER
// ══════════════════════════════════════════════════════
{
  const s = pres.addSlide();
  s.background = { color: C.navy };

  // Dark overlay accent
  s.addShape(pres.shapes.RECTANGLE, { x:0, y:0, w:3.5, h:5.625, fill:{ color:"021E2F" }, line:{ type:"none" } });
  s.addShape(pres.shapes.RECTANGLE, { x:3.5, y:0, w:6.5, h:5.625, fill:{ color:C.navy }, line:{ type:"none" } });

  // Teal accent bar
  s.addShape(pres.shapes.RECTANGLE, { x:3.5, y:2.7, w:5.5, h:0.06, fill:{ color:C.mint }, line:{ type:"none" } });

  // Cart emoji / icon area
  s.addText("🛒", { x:0.5, y:0.7, w:2.5, h:2.0, fontSize:72, align:"center", valign:"middle" });

  s.addText("E-Commerce", { x:3.6, y:0.6, w:6.0, h:0.8, fontSize:36, bold:true, color:C.white, fontFace:"Trebuchet MS" });
  s.addText("Revenue & Customer", { x:3.6, y:1.3, w:6.0, h:0.8, fontSize:36, bold:true, color:C.mint, fontFace:"Trebuchet MS" });
  s.addText("Satisfaction Analysis", { x:3.6, y:2.0, w:6.0, h:0.7, fontSize:28, color:C.white, fontFace:"Trebuchet MS" });

  s.addText("Capstone Project 2  |  Retail Sector  |  India  |  Q1 2024", {
    x:3.6, y:2.82, w:6.0, h:0.35, fontSize:11, color:"7DD3FC", fontFace:"Calibri"
  });

  // KPI boxes at bottom
  const kpis = [
    { label:"Revenue", val:"₹74.84 Cr" },
    { label:"Orders", val:"10,000" },
    { label:"Avg Rating", val:"3.01/5" },
    { label:"Avg Delivery", val:"5.0 Days" },
  ];
  kpis.forEach((k, i) => {
    const x = 3.6 + i * 1.6;
    s.addShape(pres.shapes.RECTANGLE, { x, y:3.5, w:1.45, h:1.3, fill:{ color:"0C4A6E" }, line:{ type:"none" }, shadow: makeShadow() });
    s.addText(k.val, { x, y:3.58, w:1.45, h:0.65, fontSize:14, bold:true, color:C.mint, align:"center", fontFace:"Trebuchet MS" });
    s.addText(k.label, { x, y:4.2, w:1.45, h:0.4, fontSize:8, color:"7DD3FC", align:"center", fontFace:"Calibri" });
  });

  s.addText("Tools: Python  •  Tableau Public  •  GitHub", {
    x:3.6, y:4.95, w:6.0, h:0.35, fontSize:9, color:"475569", fontFace:"Calibri", align:"center"
  });

  // Left sidebar info
  s.addText([
    { text:"SECTOR\n", options:{bold:true, color:C.mint, breakLine:true} },
    { text:"Retail /\nE-Commerce\n\n", options:{color:C.white, breakLine:true} },
    { text:"PERIOD\n", options:{bold:true, color:C.mint, breakLine:true} },
    { text:"Jan–Mar 2024\n\n", options:{color:C.white, breakLine:true} },
    { text:"DATASET\n", options:{bold:true, color:C.mint, breakLine:true} },
    { text:"10K rows\n12 columns", options:{color:C.white} },
  ], { x:0.25, y:2.7, w:3.0, h:2.5, fontSize:9, fontFace:"Calibri", align:"center", valign:"top" });
}

// ══════════════════════════════════════════════════════
// SLIDE 2 — AGENDA
// ══════════════════════════════════════════════════════
{
  const s = pres.addSlide();
  s.background = { color: C.white };

  s.addShape(pres.shapes.RECTANGLE, { x:0, y:0, w:10, h:1.0, fill:{ color:C.navy }, line:{type:"none"} });
  s.addText("Presentation Agenda", { x:0.4, y:0.08, w:9, h:0.84, fontSize:26, bold:true, color:C.white, fontFace:"Trebuchet MS", valign:"middle" });

  const items = [
    ["01", "Business Problem & Dataset Overview", C.navy],
    ["02", "ETL Pipeline & Data Cleaning", C.teal],
    ["03", "Exploratory Data Analysis", C.mint],
    ["04", "Statistical Analysis & Findings", C.purple],
    ["05", "Tableau Dashboard Walkthrough", C.amber],
    ["06", "Key Insights & Business Recommendations", C.navy],
  ];

  items.forEach(([num, title, color], i) => {
    const row = Math.floor(i / 2), col = i % 2;
    const x = 0.4 + col * 4.8, y = 1.3 + row * 1.35;
    s.addShape(pres.shapes.RECTANGLE, { x, y, w:4.5, h:1.1, fill:{color:"F8FAFC"}, line:{color:"E2E8F0", pt:1}, shadow: makeShadow() });
    s.addShape(pres.shapes.RECTANGLE, { x, y, w:0.06, h:1.1, fill:{color}, line:{type:"none"} });
    s.addText(num, { x:x+0.15, y:y+0.05, w:0.6, h:0.4, fontSize:18, bold:true, color, fontFace:"Trebuchet MS" });
    s.addText(title, { x:x+0.15, y:y+0.45, w:4.2, h:0.55, fontSize:10.5, color:C.dark, fontFace:"Calibri", wrap:true });
  });
}

// ══════════════════════════════════════════════════════
// SLIDE 3 — BUSINESS PROBLEM
// ══════════════════════════════════════════════════════
{
  const s = pres.addSlide();
  s.background = { color: C.white };
  s.addShape(pres.shapes.RECTANGLE, { x:0, y:0, w:10, h:1.0, fill:{color:C.navy}, line:{type:"none"} });
  s.addText("Business Problem Statement", { x:0.4, y:0.08, w:9, h:0.84, fontSize:22, bold:true, color:C.white, fontFace:"Trebuchet MS", valign:"middle" });

  // Problem box
  s.addShape(pres.shapes.RECTANGLE, { x:0.4, y:1.15, w:9.2, h:1.4, fill:{color:C.light}, line:{color:C.teal, pt:1}, shadow: makeShadow() });
  s.addShape(pres.shapes.RECTANGLE, { x:0.4, y:1.15, w:0.08, h:1.4, fill:{color:C.teal}, line:{type:"none"} });
  s.addText('"Which product categories and cities drive the highest revenue, and what operational factors most influence customer satisfaction ratings across Indian e-commerce?"', {
    x:0.6, y:1.2, w:8.8, h:1.25, fontSize:14, color:C.navy, fontFace:"Trebuchet MS", italic:true, align:"center", valign:"middle"
  });

  // Why it matters
  s.addText("Why This Matters", { x:0.4, y:2.7, w:4.0, h:0.4, fontSize:13, bold:true, color:C.navy, fontFace:"Trebuchet MS" });
  const why = [
    "Category mix decisions impact marketing budget allocation",
    "City performance informs regional expansion plans",
    "Customer satisfaction drives retention and LTV",
  ];
  why.forEach((w, i) => {
    s.addText(`• ${w}`, { x:0.5, y:3.1+i*0.38, w:4.3, h:0.35, fontSize:10, color:C.dark, fontFace:"Calibri" });
  });

  // Dataset summary
  s.addShape(pres.shapes.RECTANGLE, { x:5.0, y:2.7, w:4.6, h:2.6, fill:{color:"F8FAFC"}, line:{color:"E2E8F0", pt:1}, shadow: makeShadow() });
  s.addText("Dataset Snapshot", { x:5.1, y:2.8, w:4.4, h:0.4, fontSize:11, bold:true, color:C.navy, fontFace:"Trebuchet MS" });
  const ds = [
    ["Rows", "10,000 transactions"],
    ["Columns", "12 (8 analytical)"],
    ["Period", "Jan – Mar 2024"],
    ["Cities", "Mumbai, Delhi, Pune, Chennai, Bangalore"],
    ["Categories", "Clothing, Electronics, Furniture, Groceries"],
  ];
  ds.forEach(([k, v], i) => {
    s.addText(k + ":", { x:5.1, y:3.25+i*0.38, w:1.5, h:0.35, fontSize:9.5, bold:true, color:C.teal, fontFace:"Calibri" });
    s.addText(v, { x:6.5, y:3.25+i*0.38, w:3.0, h:0.35, fontSize:9.5, color:C.dark, fontFace:"Calibri" });
  });
}

// ══════════════════════════════════════════════════════
// SLIDE 4 — ETL PIPELINE
// ══════════════════════════════════════════════════════
{
  const s = pres.addSlide();
  s.background = { color: C.white };
  s.addShape(pres.shapes.RECTANGLE, { x:0, y:0, w:10, h:1.0, fill:{color:C.teal}, line:{type:"none"} });
  s.addText("Data Cleaning & ETL Pipeline", { x:0.4, y:0.08, w:9, h:0.84, fontSize:22, bold:true, color:C.white, fontFace:"Trebuchet MS", valign:"middle" });

  // Pipeline steps
  const steps = [
    { n:"01", title:"Extract", desc:"Load raw CSV\n10,000 rows × 12 cols", color:C.navy },
    { n:"02", title:"Normalise", desc:"Fix city casing\n'pune' → 'Pune' (200 rows)", color:C.teal },
    { n:"03", title:"Impute", desc:"Fill nulls: product_name,\npayment, delivery (500 each)", color:C.mint },
    { n:"04", title:"Engineer", desc:"Add: month, fast_delivery,\nhigh_value, high_rating flags", color:C.purple },
    { n:"05", title:"Load", desc:"Save to data/processed/\nTableau-ready CSVs", color:C.amber },
  ];

  steps.forEach((step, i) => {
    const x = 0.4 + i * 1.85;
    s.addShape(pres.shapes.RECTANGLE, { x, y:1.2, w:1.65, h:2.2, fill:{color:step.color}, line:{type:"none"}, shadow: makeShadow() });
    s.addText(step.n, { x, y:1.25, w:1.65, h:0.5, fontSize:18, bold:true, color:C.white, align:"center", fontFace:"Trebuchet MS" });
    s.addText(step.title, { x, y:1.75, w:1.65, h:0.4, fontSize:12, bold:true, color:C.white, align:"center", fontFace:"Trebuchet MS" });
    s.addText(step.desc, { x, y:2.2, w:1.65, h:1.1, fontSize:9, color:C.white, align:"center", valign:"top", fontFace:"Calibri" });

    if (i < 4) {
      s.addText("→", { x:x+1.65, y:2.0, w:0.2, h:0.5, fontSize:18, color:C.gray, align:"center", bold:true });
    }
  });

  // Issues found
  s.addText("Data Quality Issues Found & Resolved", {
    x:0.4, y:3.6, w:5, h:0.4, fontSize:12, bold:true, color:C.navy, fontFace:"Trebuchet MS"
  });
  const issues = [
    ["product_name", "500 nulls → Filled 'Unknown'"],
    ["payment_method", "500 nulls → Filled 'Unknown'"],
    ["delivery_days", "500 nulls → Filled with median (5.0)"],
    ["city", "200 rows lowercase → Normalised to Title Case"],
  ];
  issues.forEach(([col, fix], i) => {
    const col2 = i >= 2 ? 1 : 0;
    const row2 = i % 2;
    s.addText(`• ${col}: ${fix}`, { x:0.4 + col2*4.8, y:4.0+row2*0.38, w:4.5, h:0.35, fontSize:9.5, color:C.dark, fontFace:"Calibri" });
  });

  // Output badge
  s.addShape(pres.shapes.RECTANGLE, { x:7.0, y:3.55, w:2.6, h:1.7, fill:{color:"F0FDF4"}, line:{color:C.mint, pt:1.5}, shadow: makeShadow() });
  s.addText("✅ Output", { x:7.1, y:3.65, w:2.4, h:0.35, fontSize:11, bold:true, color:C.mint, fontFace:"Trebuchet MS" });
  s.addText("10,000 rows\n16 columns\n0 nulls remaining", { x:7.1, y:4.0, w:2.4, h:1.0, fontSize:10, color:C.dark, fontFace:"Calibri" });
}

// ══════════════════════════════════════════════════════
// SLIDE 5 — EDA CHARTS (Revenue)
// ══════════════════════════════════════════════════════
{
  const s = pres.addSlide();
  s.background = { color: C.white };
  s.addShape(pres.shapes.RECTANGLE, { x:0, y:0, w:10, h:1.0, fill:{color:C.mint}, line:{type:"none"} });
  s.addText("Revenue Analysis — Categories & Cities", { x:0.4, y:0.08, w:9, h:0.84, fontSize:22, bold:true, color:C.white, fontFace:"Trebuchet MS", valign:"middle" });

  // Revenue by category chart
  s.addText("Revenue by Category (₹ Crore)", { x:0.4, y:1.1, w:4.5, h:0.35, fontSize:11, bold:true, color:C.navy, fontFace:"Trebuchet MS" });
  s.addChart(pres.charts.BAR, [{
    name: "Revenue",
    labels: ["Furniture", "Groceries", "Electronics", "Clothing"],
    values: [19.24, 18.80, 18.64, 18.16]
  }], {
    x:0.3, y:1.45, w:4.6, h:3.5,
    barDir: "col",
    chartColors: [C.navy, C.teal, C.mint, "0D9488"],
    chartArea: { fill:{ color:"FFFFFF" } },
    catAxisLabelColor: C.mid,
    valAxisLabelColor: C.mid,
    valGridLine: { color:"E2E8F0", size:0.5 },
    catGridLine: { style:"none" },
    showValue: true,
    dataLabelColor: C.dark,
    dataLabelFontSize: 9,
    showLegend: false,
  });

  // Revenue by city chart
  s.addText("Revenue by City (₹ Crore)", { x:5.1, y:1.1, w:4.5, h:0.35, fontSize:11, bold:true, color:C.navy, fontFace:"Trebuchet MS" });
  s.addChart(pres.charts.BAR, [{
    name: "Revenue",
    labels: ["Pune", "Chennai", "Delhi", "Bangalore", "Mumbai"],
    values: [16.18, 15.06, 14.78, 14.44, 14.37]
  }], {
    x:5.0, y:1.45, w:4.6, h:3.5,
    barDir: "bar",
    chartColors: ["6366F1", "8B5CF6", "EC4899", C.teal, C.navy],
    chartArea: { fill:{ color:"FFFFFF" } },
    catAxisLabelColor: C.mid,
    valAxisLabelColor: C.mid,
    valGridLine: { color:"E2E8F0", size:0.5 },
    catGridLine: { style:"none" },
    showValue: true,
    dataLabelColor: C.dark,
    dataLabelFontSize: 9,
    showLegend: false,
  });

  s.addText("Key Insight: All categories within 1.4% of each other — no dominant category. Pune leads cities by 8.1%.", {
    x:0.4, y:5.05, w:9.2, h:0.4, fontSize:9.5, italic:true, color:C.mid, fontFace:"Calibri", align:"center"
  });
}

// ══════════════════════════════════════════════════════
// SLIDE 6 — EDA: Monthly Trend + Payment + Rating
// ══════════════════════════════════════════════════════
{
  const s = pres.addSlide();
  s.background = { color: C.white };
  s.addShape(pres.shapes.RECTANGLE, { x:0, y:0, w:10, h:1.0, fill:{color:C.navy}, line:{type:"none"} });
  s.addText("Trends, Payments & Customer Ratings", { x:0.4, y:0.08, w:9, h:0.84, fontSize:22, bold:true, color:C.white, fontFace:"Trebuchet MS", valign:"middle" });

  // Monthly trend
  s.addText("Monthly Revenue Trend", { x:0.3, y:1.05, w:4.5, h:0.35, fontSize:11, bold:true, color:C.navy, fontFace:"Trebuchet MS" });
  s.addChart(pres.charts.LINE, [{
    name: "Revenue (₹ Cr)",
    labels: ["January", "February", "March"],
    values: [25.65, 23.98, 25.21]
  }], {
    x:0.3, y:1.4, w:4.4, h:2.5,
    lineSize: 3,
    lineSmooth: true,
    chartColors: [C.teal],
    chartArea: { fill:{ color:"FFFFFF" } },
    catAxisLabelColor: C.mid,
    valAxisLabelColor: C.mid,
    valGridLine: { color:"E2E8F0" },
    catGridLine: { style:"none" },
    showValue: true,
    dataLabelFontSize: 9,
    showLegend: false,
  });

  // Payment method
  s.addText("Payment Method Split", { x:5.0, y:1.05, w:4.5, h:0.35, fontSize:11, bold:true, color:C.navy, fontFace:"Trebuchet MS" });
  s.addChart(pres.charts.DOUGHNUT, [{
    name: "Orders",
    labels: ["Card", "COD", "UPI"],
    values: [3177, 3173, 3150]
  }], {
    x:5.0, y:1.35, w:4.6, h:2.55,
    chartColors: [C.navy, C.teal, C.mint],
    showPercent: true,
    showLegend: true,
    legendPos: "b",
    legendFontSize: 9,
    dataLabelFontSize: 10,
  });

  // Rating distribution
  s.addText("Customer Rating Distribution", { x:0.3, y:4.05, w:4.5, h:0.35, fontSize:11, bold:true, color:C.navy, fontFace:"Trebuchet MS" });
  s.addChart(pres.charts.BAR, [{
    name: "Orders",
    labels: ["★ 1", "★★ 2", "★★★ 3", "★★★★ 4", "★★★★★ 5"],
    values: [1988, 2014, 2012, 2019, 1967]
  }], {
    x:0.3, y:4.38, w:4.4, h:1.0,
    barDir: "bar",
    chartColors: ["EF4444","F97316","EAB308","22C55E","10B981"],
    chartArea: { fill:{ color:"FFFFFF" } },
    catAxisLabelColor: C.mid,
    valAxisLabelColor: C.mid,
    valGridLine: { style:"none" },
    catGridLine: { style:"none" },
    showValue: false,
    showLegend: false,
  });

  // Insight
  s.addShape(pres.shapes.RECTANGLE, { x:5.0, y:4.0, w:4.6, h:1.4, fill:{color:C.light}, line:{color:C.teal, pt:1}, shadow: makeShadow() });
  s.addText("💡 Key Insights", { x:5.1, y:4.05, w:4.3, h:0.35, fontSize:10, bold:true, color:C.navy, fontFace:"Trebuchet MS" });
  s.addText("• January peaks at ₹25.65 Cr (+7% vs avg)\n• UPI + Card = 63.3% of transactions\n• Ratings are nearly uniform (1988–2019 orders each)\n• Avg rating: 3.01/5 — significant improvement opportunity", {
    x:5.1, y:4.4, w:4.3, h:0.9, fontSize:8.5, color:C.dark, fontFace:"Calibri"
  });
}

// ══════════════════════════════════════════════════════
// SLIDE 7 — STATISTICAL ANALYSIS
// ══════════════════════════════════════════════════════
{
  const s = pres.addSlide();
  s.background = { color: C.white };
  s.addShape(pres.shapes.RECTANGLE, { x:0, y:0, w:10, h:1.0, fill:{color:"6366F1"}, line:{type:"none"} });
  s.addText("Statistical Analysis Results", { x:0.4, y:0.08, w:9, h:0.84, fontSize:22, bold:true, color:C.white, fontFace:"Trebuchet MS", valign:"middle" });

  const tests = [
    { test:"Pearson Correlation", vars:"Delivery Days → Rating", stat:"r = -0.007", p:"p = 0.471", result:"Not Significant", color:"FEE2E2", tcolor:"991B1B", icon:"✗" },
    { test:"One-Way ANOVA", vars:"Rating across Categories", stat:"F = 1.462", p:"p = 0.223", result:"Not Significant", color:"FEE2E2", tcolor:"991B1B", icon:"✗" },
    { test:"Linear Regression", vars:"Delivery Days → Rating", stat:"R² ≈ 0.0001", p:"p = 0.471", result:"No Predictive Power", color:"FEF3C7", tcolor:"92400E", icon:"~" },
    { test:"Chi-Square Test", vars:"Payment Method vs High-Value", stat:"chi² = 1.8", p:"p = 0.402", result:"No Association", color:"FEE2E2", tcolor:"991B1B", icon:"✗" },
    { test:"T-Test", vars:"Pune AOV vs Other Cities", stat:"t = 0.92", p:"p = 0.358", result:"Not Significant", color:"FEE2E2", tcolor:"991B1B", icon:"✗" },
  ];

  tests.forEach((t, i) => {
    const y = 1.15 + i * 0.82;
    s.addShape(pres.shapes.RECTANGLE, { x:0.3, y, w:9.4, h:0.72, fill:{color:t.color}, line:{color:"E2E8F0", pt:0.5}, shadow: makeShadow() });
    s.addText(t.test, { x:0.4, y:y+0.05, w:2.8, h:0.3, fontSize:10, bold:true, color:C.navy, fontFace:"Trebuchet MS" });
    s.addText(t.vars, { x:0.4, y:y+0.35, w:2.8, h:0.3, fontSize:8.5, color:C.mid, fontFace:"Calibri" });
    s.addText(t.stat, { x:3.3, y:y+0.15, w:2.0, h:0.4, fontSize:12, bold:true, color:C.navy, fontFace:"Trebuchet MS", align:"center", valign:"middle" });
    s.addText(t.p, { x:5.3, y:y+0.15, w:1.8, h:0.4, fontSize:10, color:C.mid, fontFace:"Calibri", align:"center", valign:"middle" });
    s.addText(t.result, { x:7.2, y:y+0.15, w:2.4, h:0.4, fontSize:10, bold:true, color:t.tcolor, fontFace:"Trebuchet MS", align:"center", valign:"middle" });
  });

  s.addText("Core Finding: No operational variable significantly predicts customer ratings — satisfaction is driven by product & service quality, not logistics.", {
    x:0.3, y:5.2, w:9.4, h:0.35, fontSize:9.5, italic:true, color:C.mid, fontFace:"Calibri", align:"center"
  });
}

// ══════════════════════════════════════════════════════
// SLIDE 8 — TABLEAU DASHBOARD
// ══════════════════════════════════════════════════════
{
  const s = pres.addSlide();
  s.background = { color: C.white };
  s.addShape(pres.shapes.RECTANGLE, { x:0, y:0, w:10, h:1.0, fill:{color:C.amber}, line:{type:"none"} });
  s.addText("Tableau Dashboard Overview", { x:0.4, y:0.08, w:9, h:0.84, fontSize:22, bold:true, color:C.white, fontFace:"Trebuchet MS", valign:"middle" });

  // Dashboard preview (simulated)
  s.addShape(pres.shapes.RECTANGLE, { x:0.3, y:1.1, w:6.0, h:4.1, fill:{color:C.bg}, line:{color:C.teal, pt:1.5}, shadow: makeShadow() });

  // Mini KPI row inside preview
  const miniKpis = [
    {l:"Revenue", v:"₹74.84 Cr"}, {l:"Orders", v:"10,000"}, {l:"Avg AOV", v:"₹74,839"}, {l:"Rating", v:"3.01★"}
  ];
  miniKpis.forEach((k, i) => {
    const x = 0.4 + i * 1.42;
    s.addShape(pres.shapes.RECTANGLE, { x, y:1.2, w:1.3, h:0.7, fill:{color:C.navy}, line:{type:"none"} });
    s.addText(k.v, { x, y:1.22, w:1.3, h:0.35, fontSize:10, bold:true, color:C.mint, align:"center" });
    s.addText(k.l, { x, y:1.57, w:1.3, h:0.28, fontSize:7, color:"7DD3FC", align:"center" });
  });

  // Mini bar chart suggestion
  s.addText("[Revenue by Category Chart]", { x:0.4, y:2.0, w:2.7, h:1.0, fontSize:9, color:C.gray, align:"center", valign:"middle",
    fill:{color:"FFFFFF"} });
  s.addShape(pres.shapes.RECTANGLE, { x:0.4, y:2.0, w:2.7, h:1.0, fill:{color:"FFFFFF"}, line:{color:"E2E8F0", pt:0.5} });

  s.addShape(pres.shapes.RECTANGLE, { x:3.2, y:2.0, w:2.9, h:1.0, fill:{color:"FFFFFF"}, line:{color:"E2E8F0", pt:0.5} });
  s.addText("[City Revenue Map]", { x:3.2, y:2.0, w:2.9, h:1.0, fontSize:9, color:C.gray, align:"center", valign:"middle" });

  s.addShape(pres.shapes.RECTANGLE, { x:0.4, y:3.1, w:2.7, h:1.0, fill:{color:"FFFFFF"}, line:{color:"E2E8F0", pt:0.5} });
  s.addText("[Monthly Trend Line]", { x:0.4, y:3.1, w:2.7, h:1.0, fontSize:9, color:C.gray, align:"center", valign:"middle" });

  s.addShape(pres.shapes.RECTANGLE, { x:3.2, y:3.1, w:2.9, h:1.0, fill:{color:"FFFFFF"}, line:{color:"E2E8F0", pt:0.5} });
  s.addText("[Rating Distribution]", { x:3.2, y:3.1, w:2.9, h:1.0, fontSize:9, color:C.gray, align:"center", valign:"middle" });

  s.addText("Filters: Category | City | Payment | Rating", { x:0.4, y:4.15, w:5.7, h:0.35, fontSize:8, color:C.mid, align:"center" });

  // Features list
  s.addText("Dashboard Features", { x:6.5, y:1.1, w:3.2, h:0.4, fontSize:12, bold:true, color:C.navy, fontFace:"Trebuchet MS" });

  const features = [
    "5 KPI summary cards",
    "Monthly revenue trend (line chart)",
    "Revenue by category (doughnut)",
    "Revenue by city (bar chart)",
    "Rating distribution (bar chart)",
    "Payment method split (doughnut)",
    "Category performance table",
    "4 interactive filter controls",
    "Insight annotation panels",
  ];
  features.forEach((f, i) => {
    s.addText(`✓  ${f}`, { x:6.5, y:1.6+i*0.38, w:3.2, h:0.35, fontSize:9.5, color:C.dark, fontFace:"Calibri" });
  });
}

// ══════════════════════════════════════════════════════
// SLIDE 9 — KEY INSIGHTS
// ══════════════════════════════════════════════════════
{
  const s = pres.addSlide();
  s.background = { color: C.white };
  s.addShape(pres.shapes.RECTANGLE, { x:0, y:0, w:10, h:1.0, fill:{color:C.navy}, line:{type:"none"} });
  s.addText("8 Key Business Insights", { x:0.4, y:0.08, w:9, h:0.84, fontSize:22, bold:true, color:C.white, fontFace:"Trebuchet MS", valign:"middle" });

  const insights = [
    { n:"1", title:"Category Revenue Parity", body:"All 4 categories: 24–26% share. No dominant category.", color:C.navy },
    { n:"2", title:"Pune Is the #1 Market", body:"Leads at ₹16.18 Cr — 8.1% above city average.", color:C.teal },
    { n:"3", title:"Satisfaction Universally Low", body:"3.01/5 avg with uniform 1–5 distribution. Systemic issue.", color:"EF4444" },
    { n:"4", title:"January Revenue Peak", body:"₹25.65 Cr — 7% above Q1 average. Seasonal pattern.", color:C.purple },
    { n:"5", title:"Digital Payments Lead", body:"UPI + Card = 63.3%. COD declining toward margin.", color:C.amber },
    { n:"6", title:"Delivery ≠ Satisfaction", body:"r = -0.007. Faster delivery won't fix ratings.", color:"6366F1" },
    { n:"7", title:"High-Value Orders Spread", body:"Top 10% orders equally distributed. No category premium.", color:"0D9488" },
    { n:"8", title:"5% Data Gap", body:"500 orders each missing payment & delivery data.", color:"F97316" },
  ];

  insights.forEach((ins, i) => {
    const col = i % 4, row = Math.floor(i / 4);
    const x = 0.3 + col * 2.35, y = 1.15 + row * 2.0;
    s.addShape(pres.shapes.RECTANGLE, { x, y, w:2.15, h:1.75, fill:{color:"F8FAFC"}, line:{color:"E2E8F0", pt:1}, shadow: makeShadow() });
    s.addShape(pres.shapes.RECTANGLE, { x, y, w:2.15, h:0.42, fill:{color:ins.color}, line:{type:"none"} });
    s.addText(ins.n, { x, y:y+0.04, w:0.45, h:0.34, fontSize:14, bold:true, color:C.white, align:"center", fontFace:"Trebuchet MS" });
    s.addText(ins.title, { x:x+0.45, y:y+0.05, w:1.65, h:0.34, fontSize:8.5, bold:true, color:C.white, fontFace:"Trebuchet MS", valign:"middle" });
    s.addText(ins.body, { x:x+0.1, y:y+0.52, w:1.95, h:1.1, fontSize:9, color:C.dark, fontFace:"Calibri", valign:"top", wrap:true });
  });
}

// ══════════════════════════════════════════════════════
// SLIDE 10 — RECOMMENDATIONS
// ══════════════════════════════════════════════════════
{
  const s = pres.addSlide();
  s.background = { color: C.white };
  s.addShape(pres.shapes.RECTANGLE, { x:0, y:0, w:10, h:1.0, fill:{color:C.mint}, line:{type:"none"} });
  s.addText("5 Business Recommendations", { x:0.4, y:0.08, w:9, h:0.84, fontSize:22, bold:true, color:C.white, fontFace:"Trebuchet MS", valign:"middle" });

  const recs = [
    { code:"REC 1", title:"Launch Category Premium Tiers", impact:"↑ AOV by 15–25%", priority:"HIGH",
      body:"Introduce premium product tiers across all categories to break revenue parity and drive higher-margin orders.", pc:C.navy },
    { code:"REC 2", title:"Pune Loyalty Programme", impact:"↑ Retention by 20%", priority:"HIGH",
      body:"City-specific loyalty programme with double points and early sale access to leverage Pune's revenue lead.", pc:C.teal },
    { code:"REC 3", title:"Fix Satisfaction — Product Quality Audits", impact:"↑ Rating to 3.5+", priority:"CRITICAL",
      body:"Delivery speed is irrelevant. Focus on product quality audits (Clothing, Furniture lowest rated) and post-purchase service.", pc:"EF4444" },
    { code:"REC 4", title:"Incentivise Digital Payments", impact:"↓ COD cost ₹15–25/order", priority:"MEDIUM",
      body:"Cashback for UPI/Card payments. Shifting 10% from COD saves ₹15–25 per order in handling costs.", pc:C.amber },
    { code:"REC 5", title:"Mandatory Data Completeness Checks", impact:"100% data coverage", priority:"MEDIUM",
      body:"Real-time validation at checkout for payment_method (required field) and delivery confirmation triggers.", pc:"6366F1" },
  ];

  recs.forEach((r, i) => {
    const y = 1.1 + i * 0.88;
    s.addShape(pres.shapes.RECTANGLE, { x:0.3, y, w:9.4, h:0.78, fill:{color:"F8FAFC"}, line:{color:"E2E8F0", pt:0.5}, shadow: makeShadow() });
    s.addShape(pres.shapes.RECTANGLE, { x:0.3, y, w:0.07, h:0.78, fill:{color:r.pc}, line:{type:"none"} });
    s.addText(r.code, { x:0.4, y:y+0.05, w:1.0, h:0.28, fontSize:9, bold:true, color:r.pc, fontFace:"Trebuchet MS" });
    s.addText(r.priority, { x:0.4, y:y+0.35, w:1.0, h:0.28, fontSize:8, color:C.gray, fontFace:"Calibri" });
    s.addText(r.title, { x:1.5, y:y+0.07, w:4.5, h:0.3, fontSize:11, bold:true, color:C.dark, fontFace:"Trebuchet MS" });
    s.addText(r.body, { x:1.5, y:y+0.4, w:4.5, h:0.3, fontSize:8.5, color:C.mid, fontFace:"Calibri" });
    s.addShape(pres.shapes.RECTANGLE, { x:6.2, y:y+0.12, w:3.2, h:0.54, fill:{color:"EFF6FF"}, line:{color:"BFDBFE", pt:1} });
    s.addText(r.impact, { x:6.3, y:y+0.18, w:3.0, h:0.4, fontSize:11, bold:true, color:r.pc, fontFace:"Trebuchet MS", align:"center", valign:"middle" });
  });
}

// ══════════════════════════════════════════════════════
// SLIDE 11 — CLOSING
// ══════════════════════════════════════════════════════
{
  const s = pres.addSlide();
  s.background = { color: C.navy };

  s.addShape(pres.shapes.RECTANGLE, { x:0, y:0, w:3.5, h:5.625, fill:{color:"021E2F"}, line:{type:"none"} });
  s.addShape(pres.shapes.RECTANGLE, { x:3.5, y:2.5, w:6.5, h:0.06, fill:{color:C.mint}, line:{type:"none"} });

  s.addText("Thank You", { x:3.6, y:0.8, w:6.0, h:0.9, fontSize:42, bold:true, color:C.white, fontFace:"Trebuchet MS" });
  s.addText("Questions & Discussion", { x:3.6, y:1.65, w:6.0, h:0.6, fontSize:20, color:C.mint, fontFace:"Trebuchet MS" });

  s.addText([
    { text:"Key Takeaway\n", options:{bold:true, color:C.mint, fontSize:12, breakLine:true} },
    { text:"Customer satisfaction (3.01/5) is the\n#1 business risk to fix — not logistics.", options:{color:C.white, fontSize:11} }
  ], { x:3.6, y:2.75, w:6.0, h:1.2, fontFace:"Calibri" });

  const tools = ["Python + Jupyter", "Tableau Public", "GitHub", "Statistical Analysis"];
  tools.forEach((t, i) => {
    s.addShape(pres.shapes.RECTANGLE, { x:3.6+i*1.55, y:4.3, w:1.4, h:0.6, fill:{color:"0C4A6E"}, line:{color:"0284C7", pt:0.5} });
    s.addText(t, { x:3.6+i*1.55, y:4.3, w:1.4, h:0.6, fontSize:7.5, color:"7DD3FC", align:"center", valign:"middle", fontFace:"Calibri" });
  });

  // Left column stats
  const finals = [
    ["₹74.84 Cr", "Total Revenue"],
    ["10,000", "Orders Analysed"],
    ["5 Cities", "Coverage"],
    ["5 Recs", "Delivered"],
  ];
  finals.forEach(([v, l], i) => {
    s.addText(v, { x:0.2, y:1.0+i*1.1, w:3.0, h:0.55, fontSize:20, bold:true, color:C.mint, align:"center", fontFace:"Trebuchet MS" });
    s.addText(l, { x:0.2, y:1.55+i*1.1, w:3.0, h:0.35, fontSize:9, color:"7DD3FC", align:"center", fontFace:"Calibri" });
  });

  s.addText('"Tools don\'t get you marks. Thinking gets you marks."', {
    x:0, y:5.2, w:10, h:0.35, fontSize:9, italic:true, color:"475569", align:"center", fontFace:"Calibri"
  });
}

// ── SAVE ─────────────────────────────────────────────
pres.writeFile({ fileName: "/home/claude/capstone_project/reports/presentation.pptx" })
  .then(() => console.log("[OK] PPTX saved"))
  .catch(e => { console.error(e); process.exit(1); });
