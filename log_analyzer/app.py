from log_analyzer import count_errors


file_path = "app.log"

total_error =  count_errors(file_path)

print("Total Error", total_error)