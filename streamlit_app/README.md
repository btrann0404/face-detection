# Streamlit App Structure

This folder contains the organized Streamlit application code.

## Structure

```
streamlit_app/
├── app.py                 # Main entry point
├── utils.py              # Shared utilities and functions
├── views/
│   ├── home.py           # Home/landing page
│   ├── test_photo.py     # Test face recognition page
│   ├── manage_database.py # Database management page
│   ├── evaluation_results.py # Evaluation results page
│   └── about.py          # About page
└── README.md             # This file
```

## Running the App

From the project root directory:

```bash
streamlit run streamlit_app/app.py
```

Or use the convenience script:

```bash
bash run_app.sh
```

## Module Descriptions

- **app.py**: Main entry point that handles routing and navigation
- **utils.py**: Shared utilities including CSS styles, cached face loading, and distance calculations
- **views/home.py**: Landing page with hero section and call-to-action
- **views/test_photo.py**: Face recognition testing interface
- **views/manage_database.py**: Database management (add, edit, delete people and images)
- **views/evaluation_results.py**: Performance metrics and evaluation results display
- **views/about.py**: Project information and documentation

