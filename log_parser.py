import argparse
import re
from collections import Counter

def parse_log_file(log_file_path):
    """
    Parses a log file for ERROR and WARNING messages and summarizes them.
    """
    error_patterns = [
        r"ERROR: (.*)",
        r"Failed to connect: (.*)",
        r"Exception in thread (.*): (.*)"
    ]
    warning_patterns = [
        r"WARNING: (.*)",
        r"Deprecated function (.*) used"
    ]

    errors_found = []
    warnings_found = []
    total_lines = 0

    try:
        with open(log_file_path, 'r') as f:
            for line_num, line in enumerate(f, 1):
                total_lines += 1
                # Check for errors
                for pattern in error_patterns:
                    match = re.search(pattern, line, re.IGNORECASE)
                    if match:
                        errors_found.append(f"Line {line_num}: {match.group(0).strip()}")
                        break # Only log the first matching error pattern per line
                
                # Check for warnings
                for pattern in warning_patterns:
                    match = re.search(pattern, line, re.IGNORECASE)
                    if match:
                        warnings_found.append(f"Line {line_num}: {match.group(0).strip()}")
                        break # Only log the first matching warning pattern per line
    except FileNotFoundError:
        print(f"Error: Log file not found at '{log_file_path}'")
        return None
    except Exception as e:
        print(f"An error occurred while reading the log file: {e}")
        return None

    return {
        "total_lines": total_lines,
        "errors_count": len(errors_found),
        "warnings_count": len(warnings_found),
        "errors_list": errors_found,
        "warnings_list": warnings_found,
        "unique_error_messages": Counter([re.sub(r"Line \d+: ", "", err) for err in errors_found]),
        "unique_warning_messages": Counter([re.sub(r"Line \d+: ", "", warn) for warn in warnings_found])
    }

def main():
    parser = argparse.ArgumentParser(description="Parse log files for errors and warnings.")
    parser.add_argument("log_file", help="Path to the log file to parse.")
    args = parser.parse_args()

    results = parse_log_file(args.log_file)

    if results:
        print("
--- Log Analysis Report ---")
        print(f"Total Lines Processed: {results['total_lines']}")
        print(f"Total Errors Found: {results['errors_count']}")
        print(f"Total Warnings Found: {results['warnings_count']}")

        if results['errors_count'] > 0:
            print("
--- Errors ---")
            for msg, count in results['unique_error_messages'].most_common():
                print(f"  '{msg}' (Count: {count})")
            # print("
Full Error Details:")
            # for error_detail in results['errors_list']:
            #     print(f"  {error_detail}")

        if results['warnings_count'] > 0:
            print("
--- Warnings ---")
            for msg, count in results['unique_warning_messages'].most_common():
                print(f"  '{msg}' (Count: {count})")
            # print("
Full Warning Details:")
            # for warning_detail in results['warnings_list']:
            #     print(f"  {warning_detail}")
        
        if results['errors_count'] == 0 and results['warnings_count'] == 0:
            print("
No errors or warnings found in the log file.")

if __name__ == "__main__":
    main()
