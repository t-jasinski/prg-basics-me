
import csv

with open("books.csv", "r", encoding="utf-8") as file:
    content = list(csv.DictReader(file))

with open("books_fantasy.txt", "w", encoding="utf-8") as file_f:
    for row in content:
        if row["Genre"] == "Fantasy":
            file_f.write(row["Title"] + "\n")

with open("books_historical.txt", 'w' , encoding='utf-8') as file_h:
    for row_h in content:
        if row_h["Genre"] == "Historical":
            file_h.write(row_h["Title"] + "\n")

with open("books_romance.txt", 'w', encoding='utf-8') as file_r:
    for row_r in content:
        if row_r["Genre"] == "Romance":
            file_r.write(row_r["Title"] + "\n")
with open("books_classic.txt", 'w', encoding='utf-8') as file_c:
    for row_c in content:
        if row_c["Genre"] == "Romance":
            file_c.write(row_c["Title"] + "\n")