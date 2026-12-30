import csv


def read_file(raw):

    with raw.open("r", newline="", encoding="utf-8") as file:

        return list(csv.DictReader(file))
