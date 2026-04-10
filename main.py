import pandas as pd
import csv
from datetime import datetime 
from data_collect import get_date, get_amount, get_category, get_description
import matplotlib.pyplot as plt



class CSV:
    CSV_FILE = "finanace_data.csv"
    Columns  = ["date", "amount","category", "description"]

    format = "%d-%m-%Y"
    #this method is used to initalize the csv file
    @classmethod
    def initialize_csv(cls):

        try:
            pd.read_csv(cls.CSV_FILE)

        except FileNotFoundError:
            df= pd.DataFrame(columns=cls.Columns)
            df.to_csv(cls.CSV_FILE, index=False)

    # dictionary created, this is used to add data in the csv files.
    @classmethod
    def add_entry(cls, date, amount, category , description):
        new_entry = {
            "date":date,
            "amount": amount,
            "category": category,
            "description": description,
        }

            #opening the csv file 

        with open(cls.CSV_FILE, "a", newline='') as csvfile:
            writer = csv.DictWriter(csvfile, fieldnames=cls.Columns)
            writer.writerow(new_entry)
            print("Entry added successfully!") 

    @classmethod
    def get_transaction(cls,start_date,end_date):
        df= pd.read_csv(cls.CSV_FILE)
        df["date"]= pd.to_datetime(df["date"], format=CSV.format)
        start_date = datetime.strptime(start_date, CSV.format)
        end_date = datetime.strptime(end_date, CSV.format)

        mask = (df["date"] >= start_date) & (df["date"] <= end_date)
        filtered_df = df.loc[mask]

        if filtered_df.empty:
            print("No transactions found in the given date range.")
        else:
            print(f"Transactions from {start_date.strftime(CSV.format)} to {end_date.strftime(CSV.format)}:")

            print(filtered_df.to_string(index=False,formatters={"date": lambda x: x.strftime(CSV.format)}))

            total_income = filtered_df[filtered_df["category"] == "Income"]["amount"].sum()
            total_expense = filtered_df[filtered_df["category"] == "Expense"]["amount"].sum()
            print("\n Summary:")
            print(f"Total Income: ${total_income:.2f}")
            print(f"Total Expense: ${total_expense:.2f}")
            print(f"Net Saving  : ${total_income - total_expense:.2f}")

        return filtered_df





def add():
    CSV.initialize_csv()
    date=get_date("Enter the date of transaction (DD-MM-YYYY) or enter today's date:", allow_default=True)
    amount = get_amount()
    category = get_category()
    description = get_description()
    CSV.add_entry(date, amount, category, description)


def plot_transactions(df):
    df["date"] = pd.to_datetime(df["date"], format=CSV.format)
    df = df.set_index("date")
    income_df = df[df["category"] == "Income"].resample("D")["amount"].sum().fillna(0)
    expense_df = df[df["category"] == "Expense"].resample("D")["amount"].sum().fillna(0)

    plt.figure(figsize=(10, 5))
    plt.plot(income_df.index, income_df.values, label="Income", color='g')
    plt.plot(expense_df.index, expense_df.values, label="Expense", color='r')
    plt.xlabel("Date")
    plt.ylabel("Amount")
    plt.title("Income and Expense Over Time")
    plt.legend()
    plt.grid(True)
    plt.show()

def main():
    while True:
        print("\n1. Add a new transaction")
        print ("2. View transactions within a date range")
        print ("3. Exit")
        choice = input("Enter your choice (1-3):")

        if choice == "1":
            add()
        elif choice == "2":
            start_date = get_date("Enter the start date (DD-MM-YYYY):")
            end_date = get_date("Enter the end date (DD-MM-YYYY):")
            df = CSV.get_transaction(start_date, end_date)
            print("Columns in df:", df.columns)  # Debug line
            if input("Do you want to plot the transactions? (y/n):").lower() == "y":
                plot_transactions(df)
        elif choice == "3":
            print("Exiting the program. Goodbye!")
            break
        else:
            print("Invalid choice. Please enter a number between 1 and 3.")

if __name__== "__main__":
    main()





    


