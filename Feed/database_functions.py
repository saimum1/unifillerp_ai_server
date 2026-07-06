# Feed/database_functions.py
import pyodbc
from config import DB_CONNECTION_STRING

def get_buyer_list():
    """Runs the SQL for buyers"""
    conn = pyodbc.connect(DB_CONNECTION_STRING)
    cursor = conn.cursor()
    cursor.execute("SELECT Bur_Code AS BuyerId, Bur_Name AS BuyerName FROM [Planning_NW].[dbo].[VW_Buyerlist]")
    columns = [col[0] for col in cursor.description]
    results = [dict(zip(columns, row)) for row in cursor.fetchall()]
    conn.close()
    return results

def get_noc_pending():
    """Runs the SQL for pending NOCs"""
    conn = pyodbc.connect(DB_CONNECTION_STRING)
    cursor = conn.cursor()
    cursor.execute("SELECT sm.StlCode, sm.StlDesc AS Style, yrm.Status FROM [Planning_NW].[dbo].[VW_StyleMaster] sm LEFT JOIN [MC02].[dbo].[YarnNocList] yrm ON yrm.StyleCode = sm.StlCode ORDER BY yrm.UpdatedDate DESC")
    columns = [col[0] for col in cursor.description]
    results = [dict(zip(columns, row)) for row in cursor.fetchall()]
    conn.close()
    return results

def get_subcategories(style_id):
    """Runs the SQL for subcategories (Requires a parameter)"""
    conn = pyodbc.connect(DB_CONNECTION_STRING)
    cursor = conn.cursor()
    cursor.execute("SELECT cst.Sbcat_Desc as subcatname FROM [MC01].[dbo].[VW_ConsDtlall] cst WHERE cst.Stlcod = ?", [style_id])
    columns = [col[0] for col in cursor.description]
    results = [dict(zip(columns, row)) for row in cursor.fetchall()]
    conn.close()
    return results