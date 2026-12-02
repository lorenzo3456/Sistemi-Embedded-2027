import mysql.connector
from flask import jsonify

class db:
    #javaStyle int connection
    #javaStyle: db(....) -> costruttore della classe
    def __init__(self, url, user, pwd, db):
        #javaStyle this.connection ....
        self.connection = mysql.connector.connect(user=user, password=pwd, host=url, database=db)
    
    def close(self):
        if self.connection.is_connected():
            self.connection.close()
            print("Database connection closed.")

    def select(self, query):
        cursor = self.connection.cursor()
        cursor.execute(query)
        row_headers=[x[0] for x in cursor.description]
        json_data=[]
        for result in cursor.fetchall():
            json_data.append(dict(zip(row_headers, result)))
        cursor.close()
        return jsonify(json_data)
    
    def insertRaw(self, query):
        cursor = self.connection.cursor()
        cursor.execute(query)
        self.connection.commit()
        self.close()
        return "Insert ok", 200

    def insert(self, table, elements,  columns):
        cursor = self.connection.cursor()
        columns_str = ', '.join(columns)
        placeholders = ', '.join(['%s' for _ in columns])
        
        cursor.executemany(f"INSERT INTO {table} ({columns_str}) VALUES ({placeholders})", elements)

        # INSERT INTO <NOMETABELLA> (COL1, COL2)
        # VALUES (%S, %S), 
        # [ 
        #   (23, 4),
        #   (24, 7),
        #   .... 
        # ]


        self.connection.commit()
        self.close()
        return "Insert ok", 200