from openai import OpenAI
import os

# Helper functions
def open_file(file_path):
    with open(file_path, "r") as file:
        return file.read()

def write_file(file_path, content):
    with open(file_path, "w") as file:
        file.write(content)

# Initialize OpenAI client
client = OpenAI()  # Make sure your OPENAI_API_KEY is set as environment variable

# Paths
system_path = os.path.join("prompts", "system.txt")
query_path = os.path.join("prompts", "query.txt")
responses_folder = "responses"

# Ensure responses folder exists
os.makedirs(responses_folder, exist_ok=True)

# Read files
system = open_file(system_path)
query_text = open_file(query_path)

# Split query.txt into individual prompts (one per line)
queries = query_text.splitlines()

# Loop over each prompt
for i, q in enumerate(queries, start=1):
    try:
        completion = client.responses.create(
            model="gpt-4.1-mini",
            input=q,
            max_output_tokens=150,   # correct argument
            temperature=0.5
        )
        response_file = os.path.join(responses_folder, f"response_{i}.txt")
        write_file(response_file, completion.output_text)
        print(f"✅ Prompt {i} completed. Response saved to {response_file}")

    except Exception as e:
        response_file = os.path.join(responses_folder, f"response_{i}_error.txt")
        write_file(response_file, "Quota or other error: mock response used.")
        print(f"⚠️ Warning on prompt {i}: {e}")
