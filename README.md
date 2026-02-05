# System-Observability-Tools

This repository hosts a Python-based utility for automated log parsing and diagnostics, demonstrating practical application of scripting for system observability and operational efficiency.

## The Constraint

In complex system environments, manually sifting through vast log files to identify critical errors, warnings, or performance bottlenecks is a time-consuming and error-prone process. The constraint addressed here is the need for an automated, efficient, and flexible method to rapidly extract actionable insights from unstructured log data, reducing the mean time to identify and resolve operational issues. This tool aims to automate a task commonly performed by technical support and operations teams.

## The Implementation

The core of this repository is `log_parser.py`, a Python script designed to:
*   Read and process log files line by line.
*   Identify and categorize messages as `ERROR` or `WARNING` based on predefined (and extensible) regular expression patterns.
*   Provide a summary report, including the total number of lines processed, counts of errors and warnings, and a list of unique error/warning messages with their frequencies.

Python was chosen for its strong text processing capabilities, rich ecosystem of libraries (like `re` for regular expressions), and ease of scripting, making it ideal for rapid development of system utilities. The script is designed to be easily extensible for new log formats or specific diagnostic patterns. A `sample.log` is included to demonstrate its functionality.

## The Outcome

This tool streamlines the diagnostic process by automating the initial analysis of log data. By providing quick summaries of critical events, it significantly reduces the time and effort required to pinpoint system health issues. This leads to faster incident response, improved system stability, and frees up operational staff to focus on more complex problem-solving rather than manual data sifting. It translates raw operational data into immediate, actionable intelligence.