import csv
with open("13.- lectura de archivos\\csv.csv") as file:
    print("")
    reader = csv.reader(file)
    for row in reader:
        print(row)
