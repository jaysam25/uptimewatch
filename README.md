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

## Author

John Samu
