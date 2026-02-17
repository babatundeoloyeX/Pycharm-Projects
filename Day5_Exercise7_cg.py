import csv


def load_to_dict(filename):
    """
    Reads a CSV file and returns a dictionary.
    Assumes the first column is the key (e.g., student name)
    and the rest are stored as values in a list.
    """
    data_dict = {}
    with open(filename, 'r') as f:
        reader = csv.reader(f)
        for row in reader:
            if not row:  # skip empty lines
                continue
            key = row[0]  # first item is the key (like student name)
            values = row[1:]  # the rest are values (like fee, advance, etc.)
            data_dict[key] = values
    return data_dict


def main():
    filename = "studData.txt"

    print("Reading data from studData.txt and storing in dictionary...\n")

    student_dict = load_to_dict(filename)

    print("Dictionary created from file contents:")
    print(student_dict)


if __name__ == "__main__":
    main()

John Smith,VDIT,10000.0,5000.0
Diana Ross,TDIT,6000.0,800.0
Gopal Singh,EES4200,4000.0,2701.0
David Copperfield,ECB3244,4000.0,0.0
Jane Gedds,ENE3101,250.0,0.0
