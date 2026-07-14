"""Generate portfolio KPIs, charts, reports, and an executed notebook."""
from pathlib import Path
import json
import pandas as pd
import matplotlib.pyplot as plt
import matplotlib.ticker as mtick
import nbformat
from nbclient import NotebookClient

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "processed" / "retail_orders.csv"
IMG = ROOT / "images"
REPORTS = ROOT / "reports"

def money(x): return f"${x:,.2f}"

def load_data():
    return pd.read_csv(DATA, parse_dates=["order_date", "ship_date"], dtype={"postal_code":"string"})

def save_charts(df):
    IMG.mkdir(exist_ok=True)
    plt.style.use("seaborn-v0_8-whitegrid")
    monthly = df.set_index("order_date").resample("MS").agg(sales=("sales","sum"),profit=("profit","sum"))
    fig, ax = plt.subplots(figsize=(11,5)); ax.plot(monthly.index, monthly.sales, color="#176B87",lw=2)
    ax.set(title="Monthly Sales Trend",xlabel="Month",ylabel="Sales (USD)"); ax.yaxis.set_major_formatter(mtick.StrMethodFormatter('${x:,.0f}'))
    fig.tight_layout(); fig.savefig(IMG/"monthly_sales_trend.png",dpi=180); plt.close(fig)
    cat=df.groupby("category").agg(sales=("sales","sum"),profit=("profit","sum")).sort_values("sales")
    fig,ax=plt.subplots(figsize=(9,5)); cat.plot.barh(ax=ax,color=["#176B87","#F29F05"])
    ax.set(title="Category Sales and Profit",xlabel="USD",ylabel=""); ax.xaxis.set_major_formatter(mtick.StrMethodFormatter('${x:,.0f}'))
    fig.tight_layout(); fig.savefig(IMG/"category_performance.png",dpi=180); plt.close(fig)
    reg=df.groupby("region").agg(sales=("sales","sum"),profit=("profit","sum")).sort_values("sales")
    fig,ax=plt.subplots(figsize=(9,5)); reg.plot.barh(ax=ax,color=["#176B87","#F29F05"]); ax.set(title="Regional Sales and Profit",xlabel="USD",ylabel="")
    ax.xaxis.set_major_formatter(mtick.StrMethodFormatter('${x:,.0f}')); fig.tight_layout(); fig.savefig(IMG/"regional_performance.png",dpi=180); plt.close(fig)
    d=df.assign(discount_band=pd.cut(df.discount,[-.001,0,.2,.4,.6,1],labels=["0%","1–20%","21–40%","41–60%","61–100%"]))
    band=d.groupby("discount_band",observed=True).agg(sales=("sales","sum"),profit=("profit","sum")); band["margin"]=band.profit/band.sales
    fig,ax=plt.subplots(figsize=(9,5)); band.margin.plot.bar(ax=ax,color=["#2A9D8F" if x>=0 else "#D1495B" for x in band.margin])
    ax.axhline(0,color="black",lw=.8); ax.set(title="Profit Margin by Discount Band",xlabel="Discount band",ylabel="Profit margin"); ax.yaxis.set_major_formatter(mtick.PercentFormatter(1)); ax.tick_params(axis='x',rotation=0)
    fig.tight_layout(); fig.savefig(IMG/"discount_profitability.png",dpi=180); plt.close(fig)

def generate_outputs(df):
    REPORTS.mkdir(exist_ok=True)
    orders=df.groupby("order_id").agg(sales=("sales","sum"),profit=("profit","sum"))
    products=df.groupby(["product_id","product_name"]).agg(sales=("sales","sum"),profit=("profit","sum"),quantity=("quantity","sum")).reset_index()
    cats=df.groupby("category").agg(sales=("sales","sum"),profit=("profit","sum"))
    regs=df.groupby("region").agg(sales=("sales","sum"),profit=("profit","sum"))
    kpis={"Total Sales":df.sales.sum(),"Total Profit":df.profit.sum(),"Profit Margin":df.profit.sum()/df.sales.sum(),
          "Total Orders":df.order_id.nunique(),"Total Quantity":df.quantity.sum(),"Average Order Value":orders.sales.mean(),
          "Average Profit per Order":orders.profit.mean(),"Number of Customers":df.customer_id.nunique(),"Number of Products":df.product_id.nunique(),
          "Top Category":cats.sales.idxmax(),"Top Product":products.loc[products.sales.idxmax(),"product_name"],"Top Region":regs.sales.idxmax(),
          "Loss-making Orders":int((orders.profit<0).sum()),"Loss-making Products":int((products.profit<0).sum())}
    pd.DataFrame([{"kpi":k,"value":v} for k,v in kpis.items()]).to_csv(REPORTS/"kpi_summary.csv",index=False)
    sub=df.groupby("sub_category").agg(sales=("sales","sum"),profit=("profit","sum")); sub["margin"]=sub.profit/sub.sales
    worst=sub.sort_values("profit").iloc[0]; best=sub.sort_values("profit",ascending=False).iloc[0]
    high_disc=df[df.discount>0.4]; no_disc=df[df.discount==0]
    top_customer=df.groupby(["customer_id","customer_name"]).agg(sales=("sales","sum"),profit=("profit","sum")).sort_values("sales",ascending=False).iloc[0]
    evidence={"kpis":kpis,"best_subcategory":best.to_dict(),"best_subcategory_name":sub.profit.idxmax(),"worst_subcategory":worst.to_dict(),"worst_subcategory_name":sub.profit.idxmin(),
              "high_discount_margin":high_disc.profit.sum()/high_disc.sales.sum(),"zero_discount_margin":no_disc.profit.sum()/no_disc.sales.sum(),"top_customer":top_customer.to_dict()}
    (REPORTS/"analysis_evidence.json").write_text(json.dumps(evidence,indent=2,default=str),encoding="utf-8")
    findings=f"""# Key Findings

- Sales totaled **{money(kpis['Total Sales'])}** across **{kpis['Total Orders']:,} orders**, generating **{money(kpis['Total Profit'])}** profit at a **{kpis['Profit Margin']:.1%}** margin.
- **{evidence['best_subcategory_name']}** produced the highest sub-category profit ({money(best.profit)}); **{evidence['worst_subcategory_name']}** produced the largest loss ({money(worst.profit)}).
- Orders with discounts above 40% produced a **{evidence['high_discount_margin']:.1%}** margin versus **{evidence['zero_discount_margin']:.1%}** at zero discount. This is associative, not causal.
- **{kpis['Top Region']}** led regions by sales; **{kpis['Loss-making Orders']:,}** orders and **{kpis['Loss-making Products']:,}** products were loss-making on aggregate.
- The leading customer by sales generated **{money(top_customer.sales)}** in observed revenue; the dataset does not include acquisition cost or lifetime tenure.
"""
    (REPORTS/"key_findings.md").write_text(findings,encoding="utf-8")
    insights=f"""# Business Insights

## Executive Summary

The supplied line-item data records {kpis['Total Orders']:,} orders from 2014–2017. Sales reached {money(kpis['Total Sales'])}, while {kpis['Loss-making Orders']:,} orders were unprofitable. Profitability varies materially by sub-category and discount level.

## Key Findings

### 1. Overall performance is profitable but leakage is material
**Evidence:** {money(kpis['Total Profit'])} profit and {kpis['Profit Margin']:.1%} margin; {kpis['Loss-making Orders']:,} loss-making orders. **Impact:** aggregate profit masks transaction-level leakage. **Action:** review negative-profit orders monthly. **Track:** profit margin and loss-making order rate.

### 2. {evidence['worst_subcategory_name']} requires a pricing and discount review
**Evidence:** aggregate profit of {money(worst.profit)} on {money(worst.sales)} sales. **Impact:** revenue from this area dilutes portfolio profit. **Action:** audit product-level discount rules and fulfilment economics. **Track:** sub-category margin and discounted loss rate.

### 3. Deep discounts align with negative profitability
**Evidence:** >40% discount rows had {evidence['high_discount_margin']:.1%} margin versus {evidence['zero_discount_margin']:.1%} at 0%. **Impact:** indiscriminate discounting may destroy value. **Action:** require margin guardrails and test discount thresholds. **Track:** margin by discount band. This dataset supports association, not causal attribution.

### 4. {evidence['best_subcategory_name']} is the strongest profit pool
**Evidence:** {money(best.profit)} profit on {money(best.sales)} sales. **Impact:** its mix and pricing practices may be useful benchmarks. **Action:** protect availability and compare its discount mix with weak categories. **Track:** sales, margin, and stock/service metrics when available.

### 5. Customer and product concentration should be monitored
**Evidence:** {kpis['Number of Customers']:,} customers and {kpis['Number of Products']:,} products are observed; the largest customer generated {money(top_customer.sales)}. **Impact:** concentration can increase volatility. **Action:** track top-10 and top-20 shares quarterly. **Track:** customer/product revenue concentration.

## Limitations

Coverage is 2014-01-03 to 2017-12-30 for orders. The data has no returns flag, channel, unit cost, inventory, acquisition cost, marketing spend, or service-level measures. Profit is supplied rather than reconstructed. Findings are descriptive and do not prove causality or realised business impact.

## Next Steps

Add returns, costs, inventory and campaign data; validate discount guardrails through controlled tests; extend analysis with cohort retention and contribution margin.
"""
    (REPORTS/"business_insights.md").write_text(insights,encoding="utf-8")
    return kpis

def build_notebook():
    cell_numbers = iter(range(1, 100))
    def cell_id(): return f"cell-{next(cell_numbers):02d}"
    def md(s): return {"cell_type":"markdown","id":cell_id(),"metadata":{},"source":s.splitlines(True)}
    def code(s): return {"cell_type":"code","id":cell_id(),"execution_count":None,"metadata":{},"outputs":[],"source":s.splitlines(True)}
    cells=[md("# Retail Business Analysis\nA reproducible Python analysis of the supplied Superstore line-item dataset."),
      md("## Business Questions\nHow do sales and profit evolve, which products and regions contribute most, and where do discounts align with losses?"),
      code("from pathlib import Path\nimport pandas as pd\nimport matplotlib.pyplot as plt\nROOT=Path.cwd().resolve().parent if Path.cwd().name=='notebooks' else Path.cwd().resolve()\ndf=pd.read_csv(ROOT/'data/processed/retail_orders.csv',parse_dates=['order_date','ship_date'])\ndf.shape"),
      md("## Data Overview and Quality"), code("pd.DataFrame({'dtype':df.dtypes.astype(str),'missing':df.isna().sum(),'unique':df.nunique()})"),
      md("The processed table preserves all valid source rows; `row_id` is the unique line identifier."), md("## Executive KPI Overview"),
      code("orders=df.groupby('order_id').agg(sales=('sales','sum'),profit=('profit','sum'))\npd.Series({'sales':df.sales.sum(),'profit':df.profit.sum(),'margin':df.profit.sum()/df.sales.sum(),'orders':df.order_id.nunique(),'customers':df.customer_id.nunique()})"),
      md("## Sales Trend Analysis"), code("monthly=df.set_index('order_date').resample('MS').agg(sales=('sales','sum'),profit=('profit','sum'))\nmonthly.plot(subplots=True,figsize=(11,7),title=['Monthly Sales','Monthly Profit'])\nplt.tight_layout()"),
      md("Monthly volatility and year-end peaks should be interpreted descriptively because the dataset provides no promotion calendar."),
      md("## Product, Customer, Regional, and Discount Analysis"), code("display(df.groupby('sub_category').agg(sales=('sales','sum'),profit=('profit','sum')).sort_values('profit'))\ndisplay(df.groupby('region').agg(sales=('sales','sum'),profit=('profit','sum')).sort_values('sales',ascending=False))\ndisplay(df.groupby(['customer_id','customer_name']).agg(sales=('sales','sum'),profit=('profit','sum')).sort_values('sales',ascending=False).head(10))"),
      code("bands=pd.cut(df.discount,[-.001,0,.2,.4,.6,1],labels=['0%','1–20%','21–40%','41–60%','61–100%'])\nout=df.groupby(bands,observed=True).agg(sales=('sales','sum'),profit=('profit','sum'))\nout.assign(margin=out.profit/out.sales)"),
      md("Deep-discount observations are associated with weaker margins. This does not establish a causal discount effect."),
      md("## Key Findings, Recommendations, Limitations, and Next Steps\nSee `reports/business_insights.md` for evidence-linked actions. The dataset lacks returns, channels, inventory, costs and marketing inputs; future work should integrate these before causal or operational claims.")]
    nb={"cells":cells,"metadata":{"kernelspec":{"display_name":"Python 3","language":"python","name":"python3"},"language_info":{"name":"python","version":"3"}},"nbformat":4,"nbformat_minor":5}
    path=ROOT/"notebooks"/"retail_business_analysis.ipynb"
    path.write_text(json.dumps(nb,indent=1,ensure_ascii=False),encoding="utf-8")
    executed = nbformat.read(path, as_version=4)
    nbformat.validator.normalize(executed)
    NotebookClient(executed, timeout=600, kernel_name="python3").execute(cwd=str(ROOT))
    nbformat.write(executed, path)

if __name__=="__main__":
    df=load_data(); save_charts(df); generate_outputs(df); build_notebook(); print("Analysis outputs and executed notebook generated.")
