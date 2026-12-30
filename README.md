# UptimeWatch

A Python website uptime monitoring tool developed during my SkillMe DevOps internship.

## Features

- Reads website URLs from sites.txt
- Checks website availability using HTTP requests
- Displays UP or DOWN status
- Measures response times in milliseconds
- Handles connection errors and timeouts
- Returns exit code 1 when any website is DOWN
- Returns exit code 0 when all websites are UP

## Technologies

- Python
- Requests
- Git
- GitHub

## Installation

Create a Python virtual environment and install dependencies:

python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

## Usage

Run:

python check.py

Check the exit code:

echo $?

## Project Structure

check.py
sites.txt
requirements.txt
.gitignore
README.md




## Docker Usage

Build the Docker image:

docker build -t uptimewatch:week2 .

Run the container with persistent logging:

docker run --rm -v "$(pwd)/results:/app/results" uptimewatch:week2

## Persistent Results

Monitoring results are saved to:

results/uptime.log

The Docker bind mount ensures logs remain available after the container exits.

View the latest results:

tail -n 6 results/uptime.log

## Author

John Samu
