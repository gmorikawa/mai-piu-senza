# +PiuSenza

A application to manage inventory groceries products and identify tendencies of usage of each product.

## Tech Stack

* [Python 3](https://docs.python.org/3/)
* [FastAPI](https://fastapi.tiangolo.com/#create-it)
* [MongoDB](https://www.mongodb.com/)

## Getting Started

### Creating the virtual environment

First, generate the virtual environment directory.

```sh
python3 -m venv .venv
```

Then, start the shell with the virtual environment.

```sh
# on linux or mac
source .venv/bin/activate

# on windows with cmd
.venv\Scripts\activate.bat

# on windows with powershell
.venv\Scripts\Activate.ps1
```

After initializing the virtual environment you can install the dependencies with `pip`.

To exit the virtual environment just use `deactivate` command.

### Managing packages with `pip`

To keep track of the dependencies of the project, a Python project might have a `requirements.txt` file that contains all packages with the version being used. With this file, other collaborators can install the same set of packages on their machines.

To keep the package list file updated use the `freeze` command from pip and pipe the output to `requirements.txt`.

```sh
pip freeze > requirements.txt
```

To install, or reinstall, all the packages again use the install command passing the `requirements.txt` file as argument.

```sh
pip install -r requirements.txt
```

### Running the application

The script is `src/main.py`. To run the application use the `fastapi` cli tool.

```sh
fastapi dev src/main,py
```

## Configuration

### Loading environment variables

The application needs some environment variables to configure external services or third-party APIs. The variables are defined in a `.env` file at the root of this application.

The `.env` contains the following values:

```conf
# mongodb connection string
MONGO_URI=""
```
