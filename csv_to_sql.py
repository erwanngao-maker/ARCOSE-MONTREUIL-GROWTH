def save_file(file_path, content):
    """Save content to a file.""" 
    with open(file_path, 'w') as file:
        file.write(content)

def append_to_file(file_path, content):
    """Append content to a file."""
    with open(file_path, 'a') as file:
        file.write(content)

def get_line(file):
    line = file.readline()
    return line

def is_number(s):
    try:
        float(s)
        return True
    except ValueError:
        return False


def process_csv(file_path):
    csv_file= open(file_path, 'r')
    columns = get_line(csv_file).strip().split(',')
    line = get_line(csv_file)
    while line != '':
        values = line.strip().split(',')
        formatted_values = [
            v if is_number(v) else f"'{v}'"
            for v in values
        ]
        sql_insert = f"INSERT INTO data_arcose ({', '.join(columns)}) VALUES ({', '.join(formatted_values)});\n"
        append_to_file('output.sql', sql_insert)
        line = get_line(csv_file)
    csv_file.close()

process_csv('ARKOSE donnees_2025_graph.csv')