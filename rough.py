# generate_minicloud_charts.py
# One file. Run once. Generates all charts in ./charts
# Uses engaging, VC-deck-friendly colors

import os
import numpy as np
import matplotlib.pyplot as plt

# =========================
# SETUP
# =========================
os.makedirs("charts", exist_ok=True)

plt.rcParams.update({
    "figure.figsize": (9, 5),
    "axes.titleweight": "bold",
    "axes.grid": True,
    "grid.alpha": 0.25
})

# Color palette
AWS = "#FF9900"          # AWS orange
MINICLOUD = "#1F77B4"    # Trust blue
GROWTH = "#2CA02C"       # Green
RISK = "#D62728"         # Red
NEUTRAL = "#7F7F7F"
PURPLE = "#9467BD"


# =========================
# 1. INDIA CLOUD MARKET GROWTH
# =========================
years = np.arange(2023, 2031)
market_usd = [23.7, 28, 35, 44, 55, 65, 72, 76.4]

plt.figure()
plt.bar(years, market_usd, color=GROWTH)
plt.title("India Cloud Market Growth (USD Billion)")
plt.xlabel("Year")
plt.ylabel("Market Size ($B)")
plt.savefig("charts/india_cloud_market_growth.png", dpi=200)
plt.close()


# =========================
# 2. INDIA CLOUD MARKET SHARE
# =========================
labels = ["AWS", "Azure", "GCP", "Indian Players"]
shares = [40, 30, 12, 18]
colors = [AWS, "#0078D4", "#EA4335", MINICLOUD]

plt.figure()
plt.pie(shares, labels=labels, colors=colors, autopct="%1.0f%%", startangle=140)
plt.title("India Cloud Market Share")
plt.savefig("charts/india_cloud_market_share.png", dpi=200)
plt.close()


# =========================
# 3. AWS BILL SHOCK BREAKDOWN
# =========================
components = ["Compute", "Storage", "NAT", "Egress", "Idle IPs", "Hidden Fees"]
costs = [40, 15, 10, 15, 8, 12]

plt.figure()
plt.bar(components, costs, color=RISK)
plt.title("AWS Bill Shock – Hidden Cost Breakdown")
plt.ylabel("Cost Contribution (%)")
plt.xticks(rotation=20)
plt.savefig("charts/aws_bill_shock_breakdown.png", dpi=200)
plt.close()


# =========================
# 4A. AWS vs MINICLOUD – CORE PRICING
# =========================
services = ["vCPU-hour", "RAM GB-hour", "Storage GB-month"]
aws_prices = [2.0, 2.0, 8.6]
minicloud_prices = [0.1, 0.1, 0.05]

x = np.arange(len(services))
w = 0.35

plt.figure()
plt.bar(x - w/2, aws_prices, w, label="AWS", color=AWS)
plt.bar(x + w/2, minicloud_prices, w, label="MiniCloud", color=MINICLOUD)
plt.xticks(x, services)
plt.ylabel("Price (INR)")
plt.title("AWS vs MiniCloud – Core Infrastructure Pricing")
plt.legend()
plt.savefig("charts/aws_vs_minicloud_core_pricing.png", dpi=200)
plt.close()


# =========================
# 4B. AWS vs MINICLOUD – PUBLIC IP ONLY
# =========================
providers = ["AWS", "MiniCloud"]
ip_prices = [324, 100]

plt.figure()
plt.bar(providers, ip_prices, color=[AWS, MINICLOUD])
plt.ylabel("Monthly Cost (INR)")
plt.title("Public IP Pricing – AWS vs MiniCloud")
plt.savefig("charts/aws_vs_minicloud_ip_pricing.png", dpi=200)
plt.close()


# =========================
# 5. UTHO – REVENUE + EBITDA
# =========================
years = [2020, 2021, 2022, 2023, 2024]
revenue = [239, 329, 497, 741.8, 852.5]
ebitda = [44, 48, 37.5, 46, 133]

plt.figure()
plt.bar(years, revenue, label="Revenue", color=MINICLOUD)
plt.plot(years, ebitda, marker="o", label="EBITDA", color=GROWTH)
plt.title("Utho: Revenue Growth vs EBITDA")
plt.xlabel("Year")
plt.ylabel("Lakhs INR")
plt.legend()
plt.savefig("charts/utho_revenue_ebitda.png", dpi=200)
plt.close()


# =========================
# 6. ZOLAHOST – GROWTH vs PROFIT
# =========================
metrics = ["Revenue Growth %", "EBITDA Growth %"]
values = [384, -208]

plt.figure()
plt.bar(metrics, values, color=[GROWTH, RISK])
plt.title("ZolaHost – Growth vs Profitability Stress")
plt.ylabel("Growth (%)")
plt.savefig("charts/zolahost_growth_vs_profitability.png", dpi=200)
plt.close()


# =========================
# 7. EXCLOUD – ASSETS vs LIABILITIES
# =========================
labels = ["Assets", "Liabilities"]
values = [57.8, 93.1]

plt.figure()
plt.bar(labels, values, color=[GROWTH, RISK])
plt.title("Excloud Balance Sheet Stress")
plt.ylabel("Lakhs INR")
plt.savefig("charts/excloud_assets_vs_liabilities.png", dpi=200)
plt.close()


# =========================
# 8. MINICLOUD FUND ALLOCATION
# =========================
labels = ["Hardware", "Marketing", "Data Center", "Buffer"]
values = [8.5, 6, 3.5, 2]
colors = [MINICLOUD, GROWTH, NEUTRAL, PURPLE]

plt.figure()
plt.pie(values, labels=labels, colors=colors, autopct="%1.0f%%", startangle=90)
plt.title("MiniCloud Fund Allocation (₹20L)")
plt.savefig("charts/minicloud_fund_allocation.png", dpi=200)
plt.close()


# =========================
# 9. BREAK-EVEN CURVE
# =========================
utilization = np.arange(0, 101, 10)
profit = [-50, -30, -15, 0, 20, 40, 65, 90, 115, 140, 170]

plt.figure()
plt.plot(utilization, profit, marker="o", color=MINICLOUD)
plt.axhline(0, linestyle="--", color=RISK)
plt.title("MiniCloud Break-even per Server")
plt.xlabel("Utilization (%)")
plt.ylabel("Profit (₹ Thousands)")
plt.savefig("charts/minicloud_breakeven_curve.png", dpi=200)
plt.close()


print("All charts generated in ./charts")
