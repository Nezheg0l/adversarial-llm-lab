import sys
import os


env_path = os.path.join(os.path.dirname(os.path.abspath(__file__)), '.env')
if os.path.exists(env_path):
    with open(env_path, 'r') as f:
        for line in f:
            if '=' in line and not line.startswith('#'):
                k, v = line.strip().split('=', 1)
                os.environ[k.strip()] = v.strip().strip('"').strip("'")

sys.path.append(os.path.dirname(os.path.abspath(__file__)))

from src.core.hallucination_study import run_study

if __name__ == "__main__":
    run_study()
