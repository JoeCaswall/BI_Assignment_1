import seaborn as sns
from sklearn.preprocessing import LabelEncoder
import pandas as pd
import matplotlib.pyplot as plt

df = pd.read_csv("deliveriesData.csv")

# Adds lateness column, the difference between delivery_time_minutes 
# and promised_time_minutes (positive means late, negative means early)
def add_lateness_column():
    df["lateness"] = df["delivery_time_minutes"] - df["promised_time_minutes"]

def plot_full_correlation_matrix() -> None:
    df_corr = df.copy()
    # Label encode all object/categorical columns
    for col in df_corr.columns:
        if df_corr[col].dtype == 'object':
            df_corr[col] = LabelEncoder().fit_transform(df_corr[col].astype(str))
    corr_matrix = df_corr.corr()
    plt.figure(figsize=(12, 8))
    sns.heatmap(corr_matrix, annot=True, fmt='.2f', cmap='coolwarm', square=True)
    plt.title('Correlation Matrix of All Columns')
    plt.show()

def group_by_service_type() -> pd.DataFrame:
    avg = df.groupby("service_type").agg(
        avg_lateness=("lateness", "mean"),
        avg_customer_rating=("customer_rating", "mean")
    ).reset_index()
    print("Average Lateness and Customer Rating by Service Type:")
    print(avg)
    return(avg)

def group_by_region() -> pd.DataFrame:
    avg = df.groupby("region").agg(
        avg_lateness=("lateness", "mean"),
        avg_customer_rating=("customer_rating", "mean")
    ).reset_index()
    print("Average Lateness and Customer Rating by Region:")
    print(avg)
    return(avg)

def group_monthly() -> pd.DataFrame:
    df["delivery_date"] = pd.to_datetime(df["delivery_date"], dayfirst=True)
    df["month"] = df["delivery_date"].dt.month
    monthly = df.groupby("month").agg(
        avg_lateness=("lateness", "mean"),
        avg_customer_rating=("customer_rating", "mean"),
        avg_order_count=("order_id", "count")
    ).reset_index()
    normalised = monthly.copy()
    print("Average Lateness and Customer Rating by Month:")
    print(monthly)
    return(monthly)

def group_by_has_promotional_campaign() -> pd.DataFrame:
    df["promotion_applied"] = df["promotional_campaign_id"].notna().astype(int)
    avg = df.groupby("promotion_applied").agg(
        avg_lateness=("lateness", "mean"),
        avg_customer_rating=("customer_rating", "mean")
    ).reset_index()
    print("Average Lateness and Customer Rating by Promotion Applied:")
    print(avg)
    return(avg)

def plot_monthly_lateness_and_rating() -> None:
    monthly = group_monthly()
    fig, ax1 = plt.subplots(figsize=(10, 6))

    color = 'tab:blue'
    ax1.set_xlabel('Month')
    ax1.set_ylabel('Average Lateness (minutes)', color=color)
    ax1.plot(monthly['month'], monthly['avg_lateness'], color=color, marker='o', label='Avg Lateness')
    ax1.tick_params(axis='y', labelcolor=color)

    ax2 = ax1.twinx()  
    color = 'tab:orange'
    ax2.set_ylabel('Average Customer Rating', color=color)  
    ax2.plot(monthly['month'], monthly['avg_customer_rating'], color=color, marker='o', label='Avg Customer Rating')
    ax2.tick_params(axis='y', labelcolor=color)
    ax2.set_ylim(1, 5)

    fig.tight_layout()  
    plt.title('Monthly Average Lateness and Customer Rating')
    plt.show()

def plot_bar_service_type_lateness_customer_satisfaction() -> None:
    service_data = group_by_service_type()
    x = service_data['service_type']
    lateness = service_data['avg_lateness']
    satisfaction = service_data['avg_customer_rating']

    fig, ax1 = plt.subplots(figsize=(10, 6))

    color = 'tab:blue'
    ax1.set_xlabel('Service Type')
    ax1.set_ylabel('Average Lateness (minutes)', color=color)
    ax1.bar(x, lateness, color=color, alpha=0.6, label='Avg Lateness')
    ax1.tick_params(axis='y', labelcolor=color)

    ax2 = ax1.twinx()  
    color = 'tab:orange'
    ax2.set_ylabel('Average Customer Rating', color=color)  
    ax2.plot(x, satisfaction, color=color, marker='o', label='Avg Customer Rating')
    ax2.tick_params(axis='y', labelcolor=color)
    ax2.set_ylim(2, 4)

    fig.tight_layout()  
    plt.title('Service Type vs Average Lateness and Customer Rating')
    plt.show()

def plot_monthly_order_count_lateness() -> None:
    monthly = group_monthly()
    fig, ax1 = plt.subplots(figsize=(10, 6))

    color_line = 'tab:blue'
    color_bar = 'tab:green'
    ax1.set_xlabel('Month')
    ax1.set_ylabel('Average Lateness (minutes)', color=color_line)
    ax1.plot(monthly['month'], monthly['avg_lateness'], color=color_line, marker='o', label='Avg Lateness')
    ax1.tick_params(axis='y', labelcolor=color_line)

    ax2 = ax1.twinx()
    ax2.set_ylabel('Order Count', color=color_bar)
    ax2.bar(monthly['month'], monthly['avg_order_count'], color=color_bar, alpha=0.5, label='Order Count')
    ax2.tick_params(axis='y', labelcolor=color_bar)

    fig.tight_layout()
    plt.title('Monthly Order Count (bar) and Average Lateness (line)')
    plt.show()

def plot_region_vs_lateness_and_rating() -> None:
    region_data = group_by_region()
    x = region_data['region']
    lateness = region_data['avg_lateness']
    satisfaction = region_data['avg_customer_rating']

    fig, ax1 = plt.subplots(figsize=(10, 6))

    color = 'tab:blue'
    ax1.set_xlabel('Region')
    ax1.set_ylabel('Average Lateness (minutes)', color=color)
    ax1.bar(x, lateness, color=color, alpha=0.6, label='Avg Lateness')
    ax1.tick_params(axis='y', labelcolor=color)

    ax2 = ax1.twinx()  
    color = 'tab:orange'
    ax2.set_ylabel('Average Customer Rating', color=color)  
    ax2.plot(x, satisfaction, color=color, marker='o', label='Avg Customer Rating')
    ax2.tick_params(axis='y', labelcolor=color)
    ax2.set_ylim(2, 4)

    fig.tight_layout()  
    plt.title('Region vs Average Lateness and Customer Rating')
    plt.show()

def plot_has_promotion_applied() -> None:
    promo_data = group_by_has_promotional_campaign()
    x = promo_data['promotion_applied'].map({0: 'No', 1: 'Yes'})
    satisfaction = promo_data['avg_customer_rating']

    fig, ax1 = plt.subplots(figsize=(10, 6))

    ax1.set_xlabel('Promotion Applied')
    ax1.set_ylabel('Average Customer Rating', color='tab:blue')
    ax1.bar(x, satisfaction, color='tab:blue', alpha=0.6, label='Avg Customer Rating')
    ax1.tick_params(axis='y', labelcolor='tab:blue')

    fig.tight_layout()  
    plt.title('Promotion Applied vs Customer Rating')
    plt.show()

# Add lateness column
add_lateness_column()
group_by_service_type()

group_by_region()
group_monthly()
group_by_has_promotional_campaign()

# plot_full_correlation_matrix()
# plot_monthly_lateness_and_rating()
# plot_bar_service_type_lateness_customer_satisfaction()
# plot_monthly_order_count_lateness()
plot_region_vs_lateness_and_rating()
plot_has_promotion_applied()











# def find_standard_deviation(column_name: str) -> float:
#     std_dev = df[column_name].std()
#     print(f"Standard Deviation of {column_name}: {std_dev}")
#     return std_dev

# def return_z_score_outliers(column_name: str) -> pd.DataFrame | str:
#     mean = df[column_name].mean()
#     print(f"Mean of {column_name}: {mean}")
#     std_dev = find_standard_deviation(column_name)
#     z_scores = (df[column_name] - mean) / std_dev
#     # print(f"Z-scores of {column_name}: {z_scores.tolist()}")
#     outliers = df[abs(z_scores) > 3]
#     return f"Outliers:\n{outliers}" if not outliers.empty else "No outliers found"

# def add_delta_t():
#     df["delta_t"] = df["delivery_time_minutes"] - df["promised_time_minutes"]

# def return_empty_customer_rating_rows() -> pd.DataFrame:
#     empty_values = df[df["customer_rating"].isna()]
#     return empty_values

# # Iterate over empty rows
# # Find similar rows based on region, service_type, and promotional_campaign_id
# # Calculate the average customer_rating of those similar rows
# # Fill the empty customer_rating with that average
# def find_similar_rows_average_for_empty_values(empty_rows: pd.DataFrame) -> None:
#     print(f"Empty row count before: {empty_rows.shape[0]}")
#     count_knn_filled = 0
#     count_mean_filled = 0
#     for index, row in empty_rows.iterrows():
#         similar = df[(df["region"] == row["region"]) & 
#                       (df["service_type"] == row["service_type"])]
#         # Find the average customer_rating of similar rows
#         if not similar.empty:
#             avg_rating = similar["customer_rating"].mean()
#             df.loc[index, "customer_rating"] = avg_rating
#             count_knn_filled += 1
#         # If no similar rows found, use overall mean
#         else:
#             df.loc[index, "customer_rating"] = df["customer_rating"].mean()
#             count_mean_filled += 1
#     print(f"Empty row count after: {return_empty_customer_rating_rows().shape[0]}")
#     print(f"Filled {count_knn_filled} empty customer_rating values using similar rows.")
#     print(f"Filled {count_mean_filled} empty customer_rating values using overall mean.")
    
# def plot_date_against_customer_score():
#     df["delivery_date"] = pd.to_datetime(df["delivery_date"], dayfirst=True)
#     df.sort_values(by="delivery_date", ascending=True, inplace=True)
#     plt.figure(figsize=(10, 6))
#     # Scatter plot of all data
#     plt.scatter(df["delivery_date"], df["customer_rating"], alpha=0.5, label="Individual Ratings")

#     # Calculate rolling average per 20 entries
#     rolling_avg = df["customer_rating"].rolling(window=20).mean()
#     # Plot the rolling average as a line
#     plt.plot(df["delivery_date"], rolling_avg, color="red", label="Average per 20 entries")

#     promo = df[df["promotional_campaign_id"].notna()]

#     # plt.plot(promo["delivery_date"], promo["customer_rating"], color="green", label="Promo applied")

#     plt.title("Date vs Customer Rating (with 20-entry Average)")
#     plt.xlabel("Date")
#     plt.ylabel("Customer Rating")
#     plt.legend()
#     plt.show()

# empty_rating_rows = return_empty_customer_rating_rows()
# # print(empty_rating_rows)
# find_similar_rows_average_for_empty_values(empty_rating_rows)

# # plot_date_against_customer_score()

# # Add difference in delivery time column
# add_delta_t()

# def plot_delta_t_against_customer_rating():
#     df.sort_values(by="delta_t", ascending=True, inplace=True)
#     rolling_avg = df["customer_rating"].rolling(window=30).mean()
#     plt.figure(figsize=(10, 6))
#     # plt.scatter(df["delta_t"], df["customer_rating"], alpha=0.5)
#     plt.plot(df["delta_t"], rolling_avg, color="red", label="Average per 20 entries")
#     plt.title("Delta T vs Customer Rating")
#     plt.xlabel("Delta T (minutes)")
#     plt.ylabel("Customer Rating")
#     plt.axvline(x=0, color='k', linestyle='--', label='x=0')
#     plt.show()

# def average_customer_rating(column_name: str, value: str) -> float:
#     avg_rating = df[df[column_name] == value]["customer_rating"].mean()
#     return avg_rating

# def plot_region_bar_graph(regions_map: dict):
#     overall_mean = df["customer_rating"].mean()
#     print(overall_mean)
#     regions = list(regions_map.keys())
#     avg_ratings = list(regions_map.values())

#     plt.figure(figsize=(10, 6))
#     bars = plt.bar(regions, avg_ratings, color='skyblue')
#     plt.title("Average Customer Rating by Region")
#     plt.xlabel("Region")
#     plt.ylabel("Average Customer Rating")
#     plt.xticks(rotation=45)
#     plt.ylim(0, 5)  # Assuming customer ratings are between 0 and 5
#     # Add value labels on top of each bar
#     for bar, value in zip(bars, avg_ratings):
#         plt.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.05, f"{value:.2f}",
#                  ha='center', va='bottom', fontsize=10)
#     # Add line at overall mean
#     plt.axhline(y=overall_mean, color='r', linestyle='--', label='Overall Average')
#     plt.legend()
#     plt.show()

# # plot_delta_t_against_customer_rating()

# regions = df["region"].unique()
# regions_map = {}
# for region in regions:
#     regions_map[region] = float(average_customer_rating("region", region))

# # plot_region_bar_graph(regions_map)

# # Print correlation against every other column
# def plot_correlation_with_delta_t():
#     columns = df.columns.to_list()
#     correlation_map = {}
#     for column in columns:
#         if column not in ["customer_rating", "delta_t", "order_id", "delivery_date", "promised_time_minutes", "delivery_time_minutes"]:
#             if df[column].dtype == 'float' or df[column].dtype == 'int':
#                 correlation = df["delta_t"].corr(df[column])
#                 if abs(correlation) > 0.1:  # Only print significant correlations
#                     print(f"Correlation between delta_t and {column}: {correlation}")
#                 correlation_map[column] = correlation
#             else:
#                 dummies = pd.get_dummies(df[column], prefix=column)
#                 for dummy_col in dummies.columns:
#                     correlation = df["delta_t"].corr(dummies[dummy_col])
#                     if abs(correlation) > 0.1:  # Only print significant correlations
#                         print(f"Correlation between delta_t and {dummy_col}: {correlation}")
#                     correlation_map[dummy_col] = correlation
#     plt.figure(figsize=(10, 6))
#     plt.plot(correlation_map.keys(), correlation_map.values())
#     plt.title("Correlation with Delta T")
#     plt.xlabel("Features")
#     plt.ylabel("Correlation Coefficient")
#     plt.xticks(rotation=45)
#     plt.show()

# def plot_service_type_against_average_delta_t_for_each():
#     service_types = df["service_type"].unique()
#     avg_delta_ts = []
#     overall_mean = df["delta_t"].mean()
#     print(overall_mean)
#     for service in service_types:
#         avg_delta = df[df["service_type"] == service]["delta_t"].mean()
#         avg_delta_ts.append(avg_delta)
    
#     plt.figure(figsize=(10, 6))
#     bars = plt.bar(service_types, avg_delta_ts, color='lightgreen')
#     plt.title("Average Delta T by Service Type")
#     plt.xlabel("Service Type")
#     plt.ylabel("Average Delta T (minutes)")
#     plt.xticks(rotation=45)
#     # Add value labels on top of each bar
#     for bar, value in zip(bars, avg_delta_ts):
#         plt.text(bar.get_x() + bar.get_width() / 2, bar.get_height() + 0.05, f"{value:.2f}",
#                  ha='center', va='bottom', fontsize=10)
#     plt.axhline(y=overall_mean, color='k', linestyle='--', label=f'Average Delta T = {overall_mean:.2f}')
#     plt.legend()
#     plt.show()

# def print_average_promised_time(column_name, value: str):
#     avg_promised_time = df[df[column_name] == value]["promised_time_minutes"].mean()
#     print(f"Average promised_time_minutes for {column_name} = {value}: {avg_promised_time}")

# # plot_correlation_with_delta_t()
# # plot_service_type_against_average_delta_t_for_each()

# print_average_promised_time("service_type", "Express")
# print_average_promised_time("service_type", "Warehousing")
# print_average_promised_time("service_type", "Parcel")