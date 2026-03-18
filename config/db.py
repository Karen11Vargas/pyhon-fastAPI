

import pyodbc

def get_connection():
    return pyodbc.connect(
        "DRIVER={ODBC Driver 18 for SQL Server};"
        "SERVER=srvsqltoc01.intercobros.local\DEV_001;"
        "DATABASE=B4S3P7M;"
        "UID=User_BPm-05022025;"
        "PWD=RCYs365Ti2y2R4u1k)(;"
        "TrustServerCertificate=yes;"
    )

print("Conectado OK")
