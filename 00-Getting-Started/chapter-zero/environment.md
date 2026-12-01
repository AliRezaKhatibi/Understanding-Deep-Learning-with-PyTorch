# Workshop environment

From the repository root, create a Python virtual environment with python -m venv .venv, activate it, and run python -m pip install -r requirements.txt. Start jupyter lab from the root. Select the kernel from that environment.

Check the installation with import torch and print(torch.__version__). The workshop uses CPU tensors and does not require a GPU. If imports fail, compare sys.executable in the notebook with the interpreter used for pip installation.

Restart the kernel and run all cells before reporting a notebook issue. Record the Python and PyTorch versions and the full traceback.
