import re
import ast
import logging

from compliance_rules import COMPLIANCE_RULES

# Configure application logging
logging.basicConfig(
    level=logging.INFO,
    format="%(levelname)s: %(message)s"
)

def check_aws_credentials(code):
    pattern = r'AKIA[0-9A-Z]{16}'
    return not re.search(pattern, code)

def check_debug_mode(code):
    try:
        tree = ast.parse(code)

        for node in ast.walk(tree):
            if isinstance(node, ast.Assign):
                for target in node.targets:
                    if isinstance(target, ast.Name) and target.id == "DEBUG":
                        if isinstance(node.value, ast.Constant) and node.value.value is True:
                            return False

        return True

    except SyntaxError:
        return False

def check_logging(code):
    return "logging." in code

def run_compliance_checks():

    with open("app.py", "r") as file:
        code = file.read()

    checks = {
        "no_hardcoded_aws_keys": check_aws_credentials(code),
        "debug_mode_disabled": check_debug_mode(code),
        "application_logging_enabled": check_logging(code)
    }

    print("\n===== COMPLIANCE CHECK REPORT =====")

    all_passed = True

    for rule, passed in checks.items():
        if COMPLIANCE_RULES[rule]:
            status = "PASSED" if passed else "FAILED"
            print(f"{rule}: {status}")

            if not passed:
                all_passed = False

    if not all_passed:
        print("\nCompliance checks failed!")
        raise SystemExit(1)

    print("\nAll compliance checks passed successfully!")

if __name__ == "__main__":
    run_compliance_checks()