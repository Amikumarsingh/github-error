import os

def setup_test_repo(repo_path="rift_test_repo"):
    os.makedirs(os.path.join(repo_path, "src"), exist_ok=True)
    os.makedirs(os.path.join(repo_path, "tests"), exist_ok=True)

    # 1. LINTING Error (Unused Import)
    with open(os.path.join(repo_path, "src/utils.py"), "w") as f:
        f.write("import os\nimport sys\n\ndef get_status():\n    return 'Active'")

    # 2. SYNTAX Error (Missing Colon)
    with open(os.path.join(repo_path, "src/validator.py"), "w") as f:
        f.write("def validate_user(name)\n    if name:\n        return True")

    # 3. IMPORT & TYPE_ERROR (Cascading Error)
    with open(os.path.join(repo_path, "src/logic.py"), "w") as f:
        f.write("from math import non_existent_func\n\ndef calculate(val):\n    return val + '10'")

    # 4. Test File to trigger failures
    with open(os.path.join(repo_path, "tests/test_main.py"), "w") as f:
        f.write("from src.logic import calculate\n\ndef test_calc():\n    assert calculate(5) == 15")

    print(f"Test repo created at: {repo_path}")

setup_test_repo()