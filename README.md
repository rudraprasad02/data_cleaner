# File Tools Studio

A modern, web-based file management application built with Python and Streamlit.

File Tools Studio provides a collection of simple and efficient tools to clean datasets, resize images, optimize PDF and Excel files, and calculate file sizes through a user-friendly interface.

## Features

- **Dashboard:** Overview of available file tools.
- **Data Cleaning:** Upload CSV and Excel files, clean data, remove duplicates, and download cleaned datasets.
- **Photo Resizer:** Resize images with convenient output options.
- **PDF Optimizer:** Optimize and manage PDF files.
- **Excel Optimizer:** Optimize Excel workbooks.
- **File Size Calculator:** Calculate and understand file sizes.
- **Responsive UI:** Modern interface designed for desktop, tablet, and mobile screens.

## Technology Stack

- Python
- Streamlit
- Pandas
- Pillow
- OpenPyXL
- pypdf

## Installation

Clone the repository:

```bash
git clone https://github.com/rudraprasad02/data_cleaner.git
cd data_cleaner
Create a virtual environment:

```bash
python -m venv .venv
source .venv/bin/activate

pip install -r requirements.txt

streamlit run app.py	

data_cleaner/
├── app.py
├── cleaner.py
├── file_tools.py
├── test_cleaner.py
├── test_file_tools.py
├── requirements.txt
├── README.md
└── .gitignore

Author
Rudra Prasad Sahoo

GitHub: https://github.com/rudraprasad02

## License

This project is available for educational and portfolio purposes.

