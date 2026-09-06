import tkinter as tk
from tkinter import ttk

root = tk.Tk()

root.title("Crime Data Analysis System")
root.geometry("1200x700")

notebook = ttk.Notebook(root)

dashboard_tab = ttk.Frame(notebook)
search_tab = ttk.Frame(notebook)
analytics_tab = ttk.Frame(notebook)
reports_tab = ttk.Frame(notebook)

notebook.add(dashboard_tab, text="Dashboard")
notebook.add(search_tab, text="Search")
notebook.add(analytics_tab, text="Analytics")
# notebook.add(reports_tab, text="Reports")

notebook.pack(fill="both", expand=True)

from analytics import *
crime_stats = crime_by_type()

top_crime = crime_stats.index[0]

total_crimes = crime_stats.sum()

title = tk.Label(
    dashboard_tab,
    text="Crime Dashboard",
    font=("Arial", 20)
)

title.pack(pady=20)

total_label = tk.Label(
    dashboard_tab,
    text=f"Total Crimes: {total_crimes}",
    font=("Arial", 16)
)

total_label.pack(pady=10)

top_label = tk.Label(
    dashboard_tab,
    text=f"Most Common Crime: {top_crime}",
    font=("Arial", 16)
)

top_label.pack(pady=10)

crime_types = list(
    crime_by_type().index
)

crime_var = tk.StringVar()

crime_dropdown = ttk.Combobox(
    search_tab,
    textvariable=crime_var,
    values=crime_types
)

crime_dropdown.pack(pady=20)

columns = (
    "ID",
    "Date Reported",
    "Crime Description",
    "Location"
)

tree = ttk.Treeview(
    search_tab,
    columns=columns,
    show="headings"
)

for col in columns:
    tree.heading(col, text=col)

tree.pack(
    fill="both",
    expand=True
)

def perform_search():

    tree.delete(*tree.get_children())

    results = search_crime(
        crime_var.get()
    )

    for _, row in results.iterrows():

        tree.insert(
            "",
            "end",
            values=(
                row["DR_NO"],
                row["Date Rptd"],
                row["Crm Cd Desc"],
                row["LOCATION"]
            )
        )

search_btn = tk.Button(
    search_tab,
    text="Search",
    command=perform_search
)

search_btn.pack(pady=10)

analytics_text = tk.Text(
    analytics_tab,
    width=100,
    height=30
)

analytics_text.pack(
    padx=20,
    pady=20
)

top10 = crime_by_type().head(10)

analytics_text.insert(
    tk.END,
    str(top10)
)

analytics_text.insert(
    tk.END,
    "\n\nTop Hotspots\n\n"
)

analytics_text.insert(
    tk.END,
    str(hotspots())
)

# report_label = tk.Label(
#     reports_tab,
#     text="Reports Module Coming Soon",
#     font=("Arial", 18)
# )

# report_label.pack(pady=50)



root.mainloop()

