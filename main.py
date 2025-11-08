from pyodbc import connect

def main():
    connection = connect("Driver={ODBC Driver 17 for SQL Server};Server=localhost\\sql2022d;Database=AdventureWorks2017;Trusted_Connection=yes;TrustServerCertificate=yes",
                         timeout = 30)
    
    query="select count(1) as number_rows from Production.BillOfMaterials"
    
    cursor=connection.cursor()
    cursor.execute(query)
    
    rows=cursor.fetchone()
    print(f"Number of rows: {rows.number_rows}")


if __name__ == "__main__":
    main()