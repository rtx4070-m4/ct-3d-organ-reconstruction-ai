
from flask import Flask, request
import subprocess

app = Flask(__name__)

@app.route('/reconstruct', methods=['POST'])
def reconstruct():
    subprocess.run(["python","../python-core/reconstruction.py"])
    return {"status":"done"}

app.run(port=5000)
