# Business Requirements — Sales KPI Dashboard v1.0

## Business requirements
- BR-01: Provide a consolidated executive view of sales and profitability.
- BR-02: Enable users to compare performance over a selected date range.
- BR-03: Enable filtering by region, product category, sales channel and customer segment.
- BR-04: Show revenue and profit trends over time.
- BR-05: Compare sales and profitability across regions.
- BR-06: Identify leading and lagging product categories and products.
- BR-07: Display KPI definitions and calculation caveats.
- BR-08: Clearly identify the dataset and results as synthetic.

## Functional requirements
- FR-01: Load the supplied CSV dataset.
- FR-02: Validate required columns, date parsing and numeric fields.
- FR-03: Display Gross Sales, Net Revenue, Profit, Profit Margin, Orders, Units Sold and AOV.
- FR-04: Provide interactive filters for date, region, category, channel and segment.
- FR-05: Render monthly net revenue and profit trends.
- FR-06: Render regional and category comparisons.
- FR-07: Display a detailed filtered data table and allow CSV export.
- FR-08: Show a data-quality summary and KPI definitions.

## Non-functional requirements
- NFR-01: Use a readable, consistent layout suitable for an executive audience.
- NFR-02: Keep calculation logic separate from presentation where practical.
- NFR-03: Provide reproducible setup instructions.
- NFR-04: Avoid exposing personal or confidential information; dataset is synthetic.
- NFR-05: Clearly communicate limitations and avoid unsupported causal claims.

## Acceptance criteria
- Dashboard starts using the documented command.
- Filters update all relevant metrics and visualizations.
- KPI values reconcile with independently calculated values for the filtered rows.
- Empty filter results are handled gracefully.
- Synthetic-data disclaimer is visible.
