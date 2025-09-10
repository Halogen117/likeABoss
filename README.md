# Augen

GenAI-based specialised education platform for Autistic individuals.

## Installation

### Setting up the environment

1. Create a new conda environment:

```bash
conda create -n augen python=3.12
```

### Installing the package

Clone the repository and install in development mode:

```bash
git clone {repo_url}.git
cd augen
pip install -r requirements.txt
pip install -e .
```

### Setting up OpenAI API Key

1. Create a `.env` file in the root directory:
```bash
touch .env
```

2. Add your OpenAI API key to the `.env` file

[WARNING] NEVER COMMIT `.env` file to version control. It's already included in `.gitignore` and `.dockerignore`.

## Running the Application (Docker)

```bash
# Build the image
docker build -t augen .

# run with the existing .env file for local testing
docker run --env-file .env -p 8050:8050 augen
```

## Running the Application

```bash
python src/augen/app/app.py --debug
# debug is optional
```

The application should be available at `http://127.0.0.1:8050/`

## Development

- Format code: `black .`
- Sort imports: `isort .`
- Lint: `flake8`

## Project Structure

```
augen/
├── Dockerfile
├── pyproject.toml
├── requirements.txt
├── src/
│ └── augen/
│ ├── app/
│ │ ├── pages/
│ │ └── layouts/
│ └── common/
└── local_repo/
└── work_img/
```

### Required Local Files

The application requires certain local files for development:

```
local_repo/
└── assets/
    └── icons/
        └── grey/
            ├── communications.png
            ├── time.png
            ├── advocacy.png
            ├── flexibility.png
            ├── stress.png
            └── explore.png
```

These files are used for development and testing. In production, these will be served from a database or CDN.