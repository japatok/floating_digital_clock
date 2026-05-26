def count_errors(file_path):
    error_count = 0


    with open(file_path, "r") as file:
        for line in file:
            if "ERROR" in line:
                error_count += 1

    return error_count

# file_path = "app.log"
# print("Total_Error", count_errors(file_path))