# Bubble Sort Visualizer

A small, dependency-free Python project for practicing Git and GitHub while exploring the bubble sort algorithm. The program displays each comparison and swap as a terminal bar chart.

## Requirements

- Python 3.9 or newer
- A terminal that supports Unicode block characters (plain `#` is used as a fallback)

## Run it

```bash
python bubble_sort.py
python bubble_sort.py 8 3 6 1 5
python bubble_sort.py --help
```

With no numbers supplied, the visualizer sorts a built-in sample. You can provide up to 30 integers.

## Project files

- `bubble_sort.py` ? command-line visualizer and sorting function.
- `wireframe.png` ? screen concept for the terminal output.
- `test_cases.pdf` ? expected results and useful edge cases.
- `project_notes.docx` ? short project brief and suggested lab workflow.

## Algorithm

Bubble sort repeatedly compares neighboring values and swaps them when they are out of order. After each pass, the largest remaining value has moved to the end. The implementation stops early if a full pass makes no swaps.

## License

For educational use; adapt freely for your lab.
