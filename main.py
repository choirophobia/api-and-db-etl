import pandas as pd
import requests
from sqlalchemy import create_engine


#extract 
    #api
def extract_api():
    url = "https://dummyjson.com/users"
    response = requests.get(url)
    data = response.json()["users"]
    df = pd.json_normalize(data)

    return df

    #DB
def extract_db():
    engine = create_engine("postgresql://etluser:etlpass@localhost:5432/etldb")
    query = "SELECT * FROM employee_salary;"
    df = pd.read_sql(query, engine)
    return df


# transform
def transform(api_df, db_df):
    api_df = api_df[[
        "id", "firstName", "lastName", "email",
        "age", "address.city", "address.address"
    ]]

    api_df = api_df.rename(columns={
        "address.city": "city",
        "address.address": "street"
    })

    # Handle missing values
    api_df["email"] = api_df["email"].fillna("unknown@example.com")
    api_df["age"] = api_df["age"].fillna(api_df["age"].median())

    db_df["salary"] = db_df["salary"].fillna(0)
    db_df["bonus"]  = db_df["bonus"].fillna(0)

    final_df = api_df.merge(
        db_df,
        left_on="id",
        right_on="user_id",
        how="left"
    )

    final_df["salary"] = final_df["salary"].fillna(0)
    final_df["bonus"] = final_df["bonus"].fillna(0)

    return final_df





#load
def load_to_postgres(df):
    engine = create_engine("postgresql://etluser:etlpass@localhost:5432/etldb")

    df.to_sql(
        "employee_combined",
        engine,
        if_exists="replace",
        index=False
    )



def main():
    api = extract_api()
    db = extract_db()
    final = transform(api, db)
    load_to_postgres(final)
    print("ETL completed successfully!")

if __name__ == "__main__":
    main()
