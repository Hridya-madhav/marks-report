# Marks report

This repository contains marks for ten students across three subjects in
[`marks.csv`](./marks.csv). The GitHub Actions workflow runs when changes are
pushed or a pull request is opened, updated, or reopened.

The workflow runs [`report.py`](./report.py), which prints each student's
average, the overall average across all marks, and the student with the highest
total marks. The same report appears in the workflow run's **Summary**.

To run the report locally, use Python 3:

```sh
python report.py
```