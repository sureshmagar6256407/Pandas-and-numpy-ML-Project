import pandas as pd  


class Telecome : 
    def __init__(self , df): 
        self.df  = df  

    def understandingCsv (self) : 
        "-------------- understanding the csv data -------------"   
        print(self.df.head(10))
        print()
        print(self.df.tail(10))
        print()
        self.df.info()
        print()
        print(self.df.describe())
        print()
        print(self.df.columns)
        print(self.df.shape) 
        print()

    def  DataCleaning (self) :
        "------------Phase1  : Data cleaning-----------"
        #making the positive
        self.df["MonthlyCharges"]  = self.df["MonthlyCharges"].abs()  

        #making the invalid value correct
        num_cols   = self.df.select_dtypes (include=["number"]).columns
        for col in num_cols : 
            self.df[col] = pd.to_numeric(self.df[col] , errors="coerce")

        string_cols  = self.df.select_dtypes(include=["string" , "object"]).columns
        for col in string_cols : 
            self.df[col]   = self.df[col].str.strip().str.title()   


        #Droping the duplicated value 
        self.df.drop_duplicates(inplace= True)

        #Filling the null vale 
        self.df.fillna( 
            {"Partner" : "Unknown"
             ,"InternetService" :"Unknown" , 
             "PaymentMethod" :"Unknown" , 
             "TotalCharges" : 0} , 
            inplace= True 
        )

    def EDA (self) : 
        churn_yes  = self.df.loc[self.df["Churn"] == "Yes" , "CustomerID"].count()  
        print(f"churn yes customer count is : {churn_yes}")        
        total_customers = self.df.shape[0]
        churn_yes_perce = (churn_yes / total_customers * 100) if total_customers else 0
        print(f"Churn yes rate: {churn_yes_perce:.2f}%")
    

        churn_no  = self.df.loc[self.df["Churn"] == "No" ,"CustomerID"].count()
        print(f"Churn  No custoemr count is : {churn_no}")
        churn_no_perce   = (churn_no / total_customers * 100) if total_customers else 0
        print(f"churn no rate : {churn_no_perce:.2f}%")

        contract_summary = self.df.groupby("Contract").agg(
            customer_count=("CustomerID", "count"),
            churned_customers=("Churn", lambda churn: (churn == "Yes").sum()),
        )
        contract_summary["churn_percentage"] = (
            contract_summary["churned_customers"]
            / contract_summary["customer_count"]
            * 100
        )
        print(f"Customer count and churn percentage by contract type:\n{contract_summary}")

        payment_summary = self.df.groupby("PaymentMethod").agg(
            customer_count=("CustomerID", "count"),
            churned_customers=("Churn", lambda churn: (churn == "Yes").sum()),
        )
        payment_summary["churn_percentage"] = (
            payment_summary["churned_customers"]
            / payment_summary["customer_count"]
            * 100
        )
        print(f"Customer count and churn percentage by payment method:\n{payment_summary}")  
        print()


    def customer_analysis (self) : 
        """Phase 2: customer churn and value analysis."""
        df = self.df

        internet_summary = self._churn_summary("InternetService")
        print(f"Churn by internet service:\n{internet_summary}\n")

        if "SeniorCitizen" in df.columns:
            senior = df["SeniorCitizen"].replace({0: "Non-Senior Citizen", 1: "Senior Citizen"})
            print("Churn rate by senior-citizen status:\n" + self._churn_summary_values(senior).to_string())
        if "Partner" in df.columns:
            print(f"\nChurn rate by partner status:\n{self._churn_summary('Partner')}\n")

        tenure_group = pd.cut(
            df["TenureMonths"], bins=[-1, 12, 24, 48, 60, float("inf")],
            labels=["0-12 months", "13-24 months", "25-48 months", "49-60 months", "61+ months"],
        )
        print("Churn rate by tenure group:\n" + self._churn_summary_values(tenure_group).to_string())

        top_customers = df.nlargest(20, "MonthlyCharges")
        customer_columns = [c for c in ["CustomerID", "MonthlyCharges", "TenureMonths", "Contract", "Churn"] if c in df.columns]
        print(f"\nTop 20 customers by monthly charges:\n{top_customers[customer_columns].to_string(index=False)}\n")

    def business_revenue_analysis(self):
        """Phase 3: quantify churn-related revenue and customer value."""
        df = self.df
        churned = df["Churn"].eq("Yes")
        lost_monthly_revenue = df.loc[churned, "MonthlyCharges"].sum()
        print(f"Estimated lost monthly revenue from churned customers: ${lost_monthly_revenue:,.2f}")
        print("Average monthly charges by contract:\n" + df.groupby("Contract")["MonthlyCharges"].mean().round(2).to_string())
        print("\nTotal monthly revenue by internet service:\n" + df.groupby("InternetService")["MonthlyCharges"].sum().round(2).to_string())
        print("\nAverage tenure by churn status:\n" + df.groupby("Churn")["tenure"].mean().round(2).to_string())
        print("\nAverage total charges by payment method:\n" + df.groupby("PaymentMethod")["TotalCharges"].mean().round(2).to_string() + "\n")

    def advanced_analysis(self):
        """Phase 4: identify risk patterns and produce a concise business report."""
        df = self.df.copy()
        # Rank-based groups remain usable even when many customers share a charge amount.
        charge_percentile = df["MonthlyCharges"].rank(method="average", pct=True)
        df["ChargeGroup"] = pd.cut(
            charge_percentile, bins=[0, 1 / 3, 2 / 3, 1],
            labels=["Low", "Medium", "High"], include_lowest=True,
        )
        charge_churn = self._churn_summary_values(df["ChargeGroup"])
        print("Churn rate by monthly-charge group:\n" + charge_churn.to_string())

        correlation = df["tenure"].corr(df["MonthlyCharges"])
        print(f"\nTenure vs. monthly charges Pearson correlation: {correlation:.3f}")
        tenure_relationship = df.groupby(pd.cut(df["tenure"], [-1, 12, 24, 48, 60, float("inf")]), observed=False)["MonthlyCharges"].mean()
        print("Average monthly charges by tenure band:\n" + tenure_relationship.round(2).to_string())

        df["TenureGroup"] = pd.cut(
            df["tenure"], bins=[-1, 12, 24, 48, 60, float("inf")],
            labels=["0-12 months", "13-24 months", "25-48 months", "49-60 months", "61+ months"],
        )
        segment_columns = [c for c in ["Contract", "InternetService", "TenureGroup", "ChargeGroup"] if c in df.columns]
        segments = df.groupby(segment_columns, observed=False).agg(
            customers=("Churn", "size"),
            churned=("Churn", lambda values: values.eq("Yes").sum()),
        )
        segments = segments[segments["customers"] >= max(10, int(len(df) * 0.01))].copy()
        segments["churn_rate"] = segments["churned"] / segments["customers"] * 100
        top_segments = segments.sort_values(["churn_rate", "customers"], ascending=[False, False]).head(3)
        print("\nHighest-churn customer segment(s):\n" + top_segments.to_string() if not top_segments.empty else "\nNo customer segments meet the minimum sample-size threshold.")

        print("\nBUSINESS REPORT")
        overall_rate = df["Churn"].eq("Yes").mean() * 100 if len(df) else 0
        print(f"- Overall churn rate: {overall_rate:.2f}%; estimated lost monthly revenue: ${df.loc[df['Churn'].eq('Yes'), 'MonthlyCharges'].sum():,.2f}.")
        highest_charge_group = charge_churn["churn_rate"].idxmax() if not charge_churn.empty else None
        if highest_charge_group is not None:
            print(f"- {highest_charge_group} monthly-charge customers have the highest churn rate among charge groups ({charge_churn.loc[highest_charge_group, 'churn_rate']:.2f}%).")
        if not top_segments.empty:
            for segment, row in top_segments.iterrows():
                description = ", ".join(f"{name}={value}" for name, value in zip(segment_columns, segment if isinstance(segment, tuple) else (segment,)))
                print(f"- Retention priority: {description} ({row['churn_rate']:.2f}% churn, {int(row['customers'])} customers).")
            print("- Recommendations: prioritize personalized outreach to the three highest-risk segments; offer suitable contract or service alternatives, investigate early-tenure friction, and track campaign retention and revenue outcomes against a control group.")
        else:
            print("- Recommendation: use the churn and revenue breakdowns above to target sufficiently large customer groups, then measure retention outcomes.")

    def _churn_summary(self, column):
        return self._churn_summary_values(self.df[column])

    def _churn_summary_values(self, groups):
        summary = self.df.assign(_analysis_group=groups).groupby("_analysis_group", dropna=False, observed=False).agg(
            customer_count=("Churn", "size"),
            churned_customers=("Churn", lambda values: values.eq("Yes").sum()),
        )
        summary["churn_rate"] = (summary["churned_customers"] / summary["customer_count"] * 100).round(2)
        return summary


        





def main () :  
    df   = pd.read_csv("telecom_customer_churn_advanced.csv",encoding="latin1")
    t1  = Telecome(df)
    t1.understandingCsv()
    t1.DataCleaning()  
    t1.EDA()
    t1.customer_analysis()
    t1.business_revenue_analysis()
    t1.advanced_analysis()


if __name__ == "__main__" : 
    main()
         