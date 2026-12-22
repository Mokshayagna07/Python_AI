# A context manager sets up a resource and then cleans it up for you.
# The `with` statement is the usual way to use one in Python.
# Files, network connections, and database sessions all need cleanup.
# Automatic cleanup prevents locked files and leaked resources.
# This matters in FastAPI apps and AI pipelines that open many files.

# ------------------------------------------------------------
# 1. with + open(): safely write and read a file
# ------------------------------------------------------------
# open() returns a file object.
# `with` calls cleanup automatically when the block ends.

log_file = "sample_api_log.txt"

with open(log_file, "w") as file:
    # Write two short API-style log lines
    file.write("POST /predict status=200\n")
    file.write("GET /health status=200\n")
# File is closed here, even if an error happens inside the block

with open(log_file, "r") as file:
    contents = file.read()

print(contents)
# Expected output:
# POST /predict status=200
# GET /health status=200


# ------------------------------------------------------------
# 2. __enter__() and __exit__()
# ------------------------------------------------------------
# `with` works because the object defines:
#   __enter__(): runs at the start, often returns the resource
#   __exit__():  runs at the end, used for cleanup

class SimpleFile:
    def __init__(self, path, mode):
        self.path = path
        self.mode = mode
        self.file = None

    def __enter__(self):
        print("Opening file...")
        self.file = open(self.path, self.mode)
        return self.file  # this becomes the `as` variable

    def __exit__(self, exc_type, exc_value, traceback):
        # Always close the file, success or error
        if self.file:
            self.file.close()
        print("File closed.")
        return False  # False means: do not hide any error


with SimpleFile(log_file, "r") as file:
    first_line = file.readline().strip()

print("First log:", first_line)
# Expected output:
# Opening file...
# File closed.
# First log: POST /predict status=200


# ------------------------------------------------------------
# 3. Why automatic cleanup matters
# ------------------------------------------------------------
# If you forget file.close(), the file can stay locked on Windows.
# In AI jobs that read datasets, leftover open files can cause errors.
# `with` is the safe default for files used by APIs and model scripts.

print("Cleanup finished for", log_file)
# Expected output:
# Cleanup finished for sample_api_log.txt
