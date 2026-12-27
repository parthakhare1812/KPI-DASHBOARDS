from pathlib import Path
import pandas as pd
import numpy as np

ROOT = Path(__file__).resolve().parents[1]
DATA = ROOT / "data" / "synthetic_sales_orders.csv"
OUT = ROOT / "qa"
OUT.mkdir(exist_ok=True)
df = pd.read_csv(DATA, parse_dates=["order_date"])
tests = []
def check(test_id, description, passed, actual):
    tests.append({"test_id":test_id,"description":description,
                  "status":"PASS" if passed else "FAIL","actual":actual})
tol = 0.02
check("DQ-01","No missing values",df.isna().sum().sum()==0,int(df.isna().sum().sum()))
check("DQ-02","Unique order IDs",df.order_id.is_unique,int(df.order_id.duplicated().sum()))
check("DQ-03","Positive quantities",(df.quantity>0).all(),int((df.quantity<=0).sum()))
check("KPI-01","Net revenue formula",np.allclose(df.net_revenue_inr,df.gross_sales_inr-df.discount_amount_inr,atol=tol),
      int((np.abs(df.net_revenue_inr-(df.gross_sales_inr-df.discount_amount_inr))>tol).sum()))
check("KPI-02","Profit formula",np.allclose(df.profit_inr,df.net_revenue_inr-df.total_cost_inr,atol=tol),
      int((np.abs(df.profit_inr-(df.net_revenue_inr-df.total_cost_inr))>tol).sum()))
check("AGG-01","Region aggregation",abs(df.groupby("region").net_revenue_inr.sum().sum()-df.net_revenue_inr.sum())<tol,
      "regional sum compared to grand total")
results = pd.DataFrame(tests)
results.to_csv(OUT/"Local_Test_Run.csv",index=False)
print(results.to_string(index=False))
print(f"Passed {sum(results.status=='PASS')}/{len(results)} checks")
