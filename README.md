MANUFACTURING DOWNTIME & PRODUCTIVITY ANALYSIS (POWER BI)
DEPI Graduation Project
================================================================================

Hi there! Welcome to the documentation for our Manufacturing Downtime Power BI 
project. We built this report to give plant managers, supervisors, and planners 
a straightforward, practical way to track line efficiency, figure out what is 
actually causing production delays, and plan ahead for tomorrow's schedule.

Instead of digging through raw spreadsheets, decision-makers can use this 
dashboard to see where time is being lost, separate equipment issues from 
operator-related mistakes, test cost-saving scenarios, and estimate how many 
batches the line can realistically handle the next day.


--------------------------------------------------------------------------------
THE TEAM
--------------------------------------------------------------------------------
- Hager Amr Mahmoud
- Roqaya Mohamed Sabry
- Samah Mohamed Abdullah Manzour
- Abdullah Fathy Mohamed
- Mohamed Ayman Saber
- Fady Tarek Mohamed


--------------------------------------------------------------------------------
WHAT'S INSIDE THE REPORT (7 PAGES)
--------------------------------------------------------------------------------
1. Home
   A clean starting screen with quick navigation tiles to jump straight into 
   any of the six analytical dashboards.

2. Executive Overview
   The big-picture view. Tracks total downtime hours, batch counts, line 
   efficiency, and downtime trends over time, broken down by product, 
   operator, and stoppage factor.

3. Production
   Compares actual run time against target batch standards across different 
   beverage SKUs (600 ml vs. 2 L bottles) to highlight where batches are 
   running longer than planned.

4. Downtime Causes
   A deeper diagnostic page with Daily, MTD, and YTD views. Includes a root-cause 
   ranking, frequency vs. severity scatter plot, priority register, and an 
   interactive AI decomposition tree to drill into specific bottlenecks.

5. Operator Analysis
   Looks at human-related downtime factors (like batch changes, adjustments, 
   and coding errors) alongside batch efficiency across our four operators 
   (Charlie, Dee, Dennis, and Mac) to help guide fair, targeted training.

6. Financial What-If Simulator
   An interactive calculator where managers can adjust assumed downtime cost 
   per hour (default: $200/hr) and target reduction goals (default: 20%) to 
   estimate potential cost savings and recovered production hours.

7. Production Optimization & Planning
   Uses predicted downtime figures to estimate available line time and 
   recommend a realistic batch count for the next operational day.


--------------------------------------------------------------------------------
HOW THE DATA MODEL WORKS
--------------------------------------------------------------------------------
Behind the visuals is a 12-table Star Schema inside `Manufacturing Downtime.pbix`:

- Core Fact Tables:
  * Fact_Line_productivity (100,000 batches with start/end times and duration)
  * Fact_Downtime_Long (150,478 individual downtime event logs in minutes)

- Dimension & Lookup Tables:
  * Dim_Date (Calendar dates, months, and years)
  * Dim_Products (6 beverage SKUs, bottle sizes, and minimum batch times)
  * Dim_Operator (Mac, Dee, Charlie, and Dennis)
  * Dim_Downtime_factors (12 stoppage causes tagged by Operator Error: Yes/No)
  * Dim_downtime_predictions (Batch-level downtime forecasts)

- Helper & Parameter Tables:
  * DAX_Measures & s measure (Organized KPI and time-intelligence formulas)
  * Downtime Period (Powers the Daily, MTD, and YTD bookmark toggles)
  * Assumed Cost Per Hour & Target Reduction Pct (What-if simulation sliders)


--------------------------------------------------------------------------------
A FEW NOTES ON INTERPRETING THE NUMBERS
--------------------------------------------------------------------------------
- Period Filters: Several dashboard pages are filtered to October 2024 as the 
  active reporting window. Use the top slicers or period toggles (Daily, MTD, 
  YTD) to explore other timeframes.
- Financial & Planning Outputs: The savings in the Financial What-If page and 
  the batch counts in the Planning page are scenario estimates based on 
  historical averages and model assumptions—meant to guide planning rather 
  than serve as guaranteed commitments.
- Fair Operator Context: "Operator Error" reflects how a stoppage cause is 
  categorized in the log, not personal fault. Always compare similar product 
  mixes and shift conditions before drawing conclusions.


--------------------------------------------------------------------------------
FILES & PROJECT ASSETS
--------------------------------------------------------------------------------
- manufacturing.downtime.pbix       : Main Power BI Desktop report file
- https://docs.google.com/document/d/1xTVml_qlxzwECo0DeXak7lrt4-AWuliTEch-fmHGrHk/edit?tab=t.0 : Full project documentation & screenshots
- README.txt                        : Quick-start project overview (this file)
- https://1drv.ms/f/c/4B965A21085CE3F8/IgA6COsH3wsoSYpnLw3hUa1bAbIs7aNRPNByqB69WHgnaA4?e=5ij25L : Illustration video, presentation, and project content
