import pymysql
import csv
import configparser

# initialize connection to my sql database
parser = configparser.ConfigParser()
parser.read('pipeline.conf')
def extract_mysql():
    connection = pymysql.connect(
        host=parser.get('mysql', 'hostname'),
        user=parser.get('mysql', 'username'),
        password=parser.get('mysql', 'password'),
        database=parser.get('mysql', 'database'),
        port=parser.getint('mysql', 'port')
    )

    return connection

if __name__ == "__main__":
    connection = extract_mysql()
    if connection:
        print("Connection established successfully!")

        try:
            with connection.cursor() as cursor:
                cursor.execute("SELECT * FROM orders")
                rows = cursor.fetchall()

                with open('orders_extract.csv', 'w', newline='') as csvfile:
                    csvwriter = csv.writer(csvfile)
                    csvwriter.writerow([i[0] for i in cursor.description])  # write headers
                    csvwriter.writerows(rows)

                print("Data extracted and saved to orders_extract.csv successfully!")
        except Exception as e:
            print(f"An error occurred: {e}")

        finally:
            connection.close()
    else:
        print("Failed to establish connection.")


