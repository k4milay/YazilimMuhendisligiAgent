PRICE_MULTIPLIER = 1.15


def validate_data(data):
    if not isinstance(data, list):
        raise TypeError("data must be a list")
    if not all(isinstance(item, (int, float)) for item in data):
        raise ValueError("all items in data must be numbers")


def calculate_adjusted_values(data, multiplier=PRICE_MULTIPLIER):
    return [item * multiplier for item in data]


def format_totals(values):
    return [f"Total: {value:.2f}" for value in values]


def print_lines(lines):
    for line in lines:
        print(line)


def append_results_to_log(results, log_file="log.txt"):
    with open(log_file, "a") as file:
        file.write(f"{results}\n")


def process_data(data):
    validate_data(data)
    adjusted_values = calculate_adjusted_values(data)
    formatted_totals = format_totals(adjusted_values)
    print_lines(formatted_totals)
    append_results_to_log(adjusted_values)
    return adjusted_values
