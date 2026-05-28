import pandas as pd 
import matplotlib.pyplot as plt


df = pd.read_csv("data/cleaned_amazon_sales.csv")

total_sales = df["amount"].sum()
total_successfull_orders = df["order_id"].nunique()
avg_order_value = total_sales/total_successfull_orders

print(f"Total Revenue: ${total_sales:,.2f}")
print(f"Total Successful Orders: {total_successfull_orders}")
print(f"Average Order Value: ${avg_order_value:.2f}")

# Top states by sales

top_states = df.groupby('ship-state')['amount'].sum().sort_values(ascending=False).head(10)
print("\nTop 10 States by Sales:\n")
print(top_states)

print("Top 3 states contribute a disproportionately large share of revenue,\nindicating regional dependency and potential expansion opportunities in underperforming states.")

# Top categories by sales

top_categories = df.groupby('category')['amount'].sum().sort_values(ascending=False).head(10)
print("\nTop 10 Categories by Sales:\n")
print(top_categories)

top_1_category = top_categories.index[0]

print(f"\nThe top category is '{top_1_category}', which significantly outperforms other categories, suggesting a strong consumer preference and potential for focused marketing efforts in this segment.")

# Fulfillment analysis

fulfillment = df.groupby('fulfilment')['amount'].sum()
print("\nSales by Fulfillment Method:\n")
print(fulfillment)

fulfillment_top = fulfillment.idxmax()
print(f"\nThe '{fulfillment_top}' fulfillment method generates the highest sales, indicating its efficiency and customer preference, which could guide future logistics and fulfillment strategies.\nMaybe Prime users prefer faster delivery options, while non-Prime users may opt for standard shipping, reflecting different purchasing behaviors and expectations between the two groups.")

# Month wise sales trend

monthly_sales = df[df['month'] != 3].groupby('month')['amount'].sum().sort_values(ascending=False)
print("\nMonthly Sales Trend:\n")
print(monthly_sales)

peak_month = monthly_sales.idxmax()
print(f"\nThe peak sales month is {peak_month}, which may be influenced by seasonal factors, promotions, or consumer behavior patterns, suggesting opportunities for targeted marketing campaigns during this period.")
# Sales by Size

size_sales = df.groupby('size')['amount'].sum().sort_values(ascending=False)
print("\nSales by Size:\n")
print(size_sales)

top3_sizes = size_sales.head(3).index.tolist()
print(f"\nThe top 3 sizes contributing to sales are: {', '.join(top3_sizes)}. This indicates a strong consumer preference for these sizes, which could inform inventory management and product development strategies to focus on these popular options.")



df.groupby('month')['amount'].sum().plot(kind='line', marker='o')
plt.title('Monthly Sales Trend')
plt.xlabel('Month')
plt.ylabel('Sales')
plt.show()