# Purchase Fill Rate Analytics — Microsoft Fabric + Power BI

Sample project built on the public AdventureWorks purchasing dataset.

## Problem
Purchasing had no view of how much of each order suppliers actually delivered, by vendor or product.

## Architecture
- **Bronze:** raw CSVs in a Fabric lakehouse (`Files/Raw/`)
- **Silver:** 11 cleaned Delta tables (`adventureworks_*`)
- **Gold:** star schema with `fact_purchase_line`, `dim_product`, `dim_vendor` and `dim_date`
- **Semantic model:** Direct Lake (`sm_fillrate`), built with the Power BI MCP server and Copilot in VS Code
- **Report:** PBIP/PBIR project authored with `powerbi-report-author`

## Data model
- Active relationships: product, vendor, and date on order_date
- Inactive relationship: date on due_date
- Product hierarchy: category > subcategory > product

## Measures
Total Order Qty, Total Received Qty, Total Stocked Qty, Total Ordered Cost, Total Received Cost, Fill Rate (Qty), Net Fill Rate (Qty), Fill Rate (Cost), Cost Shortfall

## Dashboard
Fill rate by quantity and cost, cost shortfall, monthly trend, the 10 vendors with the lowest fill rate, and drill-down by product category.

![Dashboard](images/dash.png)
![Lakehouse](images/Lakehouse.png)
![Semantic model](images/semantic_model.png)

## Incremental refresh
In production, new purchasing lines arrive daily into Bronze (`Files/Raw/`), are merged incrementally into Silver/Gold Delta tables on `purchase_order_detail_id`, and Direct Lake reads the updated Parquet/Delta files without full dataset reloads.

## Before vs. after (manual Excel)
- **Before:** manual CSV exports, VLOOKUPs across orders, products and vendors, and slow monthly refreshes prone to broken formulas.
- **After:** automated Bronze–Silver–Gold lakehouse pipeline and Direct Lake star schema with consistent fill-rate KPIs and instant drill-down by vendor and product category.

## Decision supported
Focus supplier reviews on the vendors and categories with the largest shortfall.

## Grain
One row per purchase order line (`purchase_order_detail_id`), dated by `order_date`.
